from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.utils import timezone
from django.db import models
from .models import Faculty, Level, Chapter, Question, UserAttempt, WrongAnswer, ShortcutSheet
from .serializers import (FacultySerializer, LevelSerializer, ChapterSerializer,
                          QuestionSerializer, AdminQuestionSerializer, WrongAnswerSerializer,
                          ShortcutSheetSerializer)
import random

class FacultyListView(generics.ListCreateAPIView):
    queryset = Faculty.objects.all()
    serializer_class = FacultySerializer

class FacultyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Faculty.objects.all()
    serializer_class = FacultySerializer

class LevelListView(generics.ListCreateAPIView):
    serializer_class = LevelSerializer

    def get_queryset(self):
        queryset = Level.objects.all()
        faculty_id = self.request.query_params.get('faculty_id')
        if faculty_id:
            queryset = queryset.filter(faculty_id=faculty_id)
        return queryset

class LevelDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Level.objects.all()
    serializer_class = LevelSerializer

class ChapterListView(generics.ListCreateAPIView):
    serializer_class = ChapterSerializer

    def get_queryset(self):
        queryset = Chapter.objects.all()
        level_id = self.request.query_params.get('level_id')
        if level_id:
            queryset = queryset.filter(level_id=level_id)
        return queryset

class ChapterDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Chapter.objects.all()
    serializer_class = ChapterSerializer

class QuestionPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class QuestionListView(generics.ListCreateAPIView):
    serializer_class = QuestionSerializer
    pagination_class = QuestionPagination

    def get_queryset(self):
        queryset = Question.objects.all()
        chapter_id = self.request.query_params.get('chapter_id')
        if chapter_id:
            queryset = queryset.filter(chapter_id=chapter_id)
        return queryset

    def get_serializer_class(self):
        if self.request.method in ['POST', 'PUT', 'PATCH'] or self.request.query_params.get('full'):
            return AdminQuestionSerializer
        return QuestionSerializer

    def create(self, request, *args, **kwargs):
        # Disable pagination for write operations
        self.pagination_class = None
        return super().create(request, *args, **kwargs)

class QuestionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = AdminQuestionSerializer

class CombinedQuestionListView(generics.ListAPIView):
    serializer_class = QuestionSerializer
    pagination_class = QuestionPagination

    def get_queryset(self):
        level_id = self.request.query_params.get('level_id')
        if level_id:
            questions = list(Question.objects.filter(chapter__level_id=level_id))
            random.shuffle(questions)
            return questions
        return Question.objects.none()

class SubmitAttemptView(APIView):
    def post(self, request):
        data = request.data
        level_id = data.get('level_id')
        answers = data.get('answers', {}) # format: { "question_id": "A" }
        question_ids = data.get('question_ids', [])

        if not level_id:
            return Response({'error': 'level_id is required.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            level = Level.objects.get(id=level_id)
        except Level.DoesNotExist:
            return Response({'error': 'Level not found.'}, status=status.HTTP_404_NOT_FOUND)

        score = 0
        q_ids_to_process = question_ids if question_ids else list(answers.keys())
        total_questions = len(q_ids_to_process)
        correct_answers_dict = {}
        explanations_dict = {}

        questions = Question.objects.filter(id__in=q_ids_to_process)
        
        for question in questions:
            q_id_str = str(question.id)
            correct_answers_dict[q_id_str] = question.correct_answer
            explanations_dict[q_id_str] = question.explanation
            
            # Key in JSON answers dict could be string
            user_ans = answers.get(q_id_str)
            if not user_ans and question.id in answers:
                user_ans = answers.get(question.id)
                
            if user_ans and question.correct_answer == user_ans:
                score += 1

        # Save Attempt
        UserAttempt.objects.create(
            user=request.user if request.user.is_authenticated else None,
            level=level,
            score=score,
            total_questions=total_questions
        )

        # Track wrong answers per session
        session_id = data.get('session_id', '').strip()
        if session_id:
            for question in questions:
                q_id_str = str(question.id)
                user_ans = answers.get(q_id_str) or answers.get(question.id)
                if user_ans and user_ans != question.correct_answer:
                    updated = WrongAnswer.objects.filter(
                        session_id=session_id, question=question
                    ).update(wrong_count=models.F('wrong_count') + 1, last_attempted=timezone.now())
                    if not updated:
                        WrongAnswer.objects.create(session_id=session_id, question=question, wrong_count=1)

        return Response({
            'score': score,
            'total': total_questions,
            'correct_answers': correct_answers_dict,
            'explanations': explanations_dict
        })


class WrongAnswerPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 50


class WrongAnswerListView(generics.ListAPIView):
    serializer_class = WrongAnswerSerializer
    pagination_class = WrongAnswerPagination

    def _base_queryset(self):
        """Full level queryset (no chapter filter) — used for stats."""
        session_id = self.request.query_params.get('session_id', '')
        level_id = self.request.query_params.get('level_id')
        threshold = int(self.request.query_params.get('threshold', 4))
        qs = WrongAnswer.objects.filter(
            session_id=session_id,
            wrong_count__gte=threshold
        ).select_related('question__chapter')
        if level_id:
            qs = qs.filter(question__chapter__level_id=level_id)
        return qs

    def get_queryset(self):
        qs = self._base_queryset()
        chapter_id = self.request.query_params.get('chapter_id')
        if chapter_id:
            qs = qs.filter(question__chapter_id=chapter_id)
        return qs.order_by('-wrong_count')

    def list(self, request, *args, **kwargs):
        # Build chapter stats from full level queryset (ignores chapter_id filter)
        full_qs = self._base_queryset()
        chapter_data = {}
        for wa in full_qs:
            ch_id = wa.question.chapter_id
            ch_name = wa.question.chapter.name
            if ch_id not in chapter_data:
                chapter_data[ch_id] = {
                    'id': ch_id, 'name': ch_name,
                    'total': 0, 'has_critical': False, 'has_focus': False,
                }
            chapter_data[ch_id]['total'] += 1
            if wa.wrong_count >= 8:
                chapter_data[ch_id]['has_critical'] = True
            if wa.wrong_count < 5:
                chapter_data[ch_id]['has_focus'] = True

        total = full_qs.count()
        stats = {
            'total':      total,
            'critical':   full_qs.filter(wrong_count__gte=8).count(),
            'needs_work': full_qs.filter(wrong_count__gte=5, wrong_count__lt=8).count(),
            'focus':      full_qs.filter(wrong_count__lt=5).count(),
            'chapters':   list(chapter_data.values()),
        }

        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        serializer = self.get_serializer(page, many=True)
        response = self.get_paginated_response(serializer.data)
        response.data['stats'] = stats
        return response


class WrongAnswerDetailView(APIView):
    def get(self, request, question_id):
        session_id = request.query_params.get('session_id', '')
        wa, _ = WrongAnswer.objects.get_or_create(
            session_id=session_id,
            question_id=question_id,
            defaults={'wrong_count': 0, 'notes': ''},
        )
        return Response({'notes': wa.notes, 'wrong_count': wa.wrong_count})

    def patch(self, request, question_id):
        session_id = request.query_params.get('session_id', '')
        wa, _ = WrongAnswer.objects.get_or_create(
            session_id=session_id,
            question_id=question_id,
            defaults={'wrong_count': 0, 'notes': ''},
        )
        wa.notes = request.data.get('notes', wa.notes)
        wa.save(update_fields=['notes'])
        return Response({'notes': wa.notes})

    def delete(self, request, question_id):
        session_id = request.query_params.get('session_id', '')
        WrongAnswer.objects.filter(session_id=session_id, question_id=question_id).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ShortcutSheetListView(generics.ListAPIView):
    serializer_class = ShortcutSheetSerializer

    def get_queryset(self):
        qs = ShortcutSheet.objects.all()
        level_id = self.request.query_params.get('level_id')
        if level_id:
            qs = qs.filter(level_id=level_id)
        return qs.order_by('title')


class ShortcutSheetDetailView(generics.RetrieveAPIView):
    queryset = ShortcutSheet.objects.all()
    serializer_class = ShortcutSheetSerializer
