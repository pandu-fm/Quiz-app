from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Faculty, Level, Chapter, Question, UserAttempt
from .serializers import FacultySerializer, LevelSerializer, ChapterSerializer, QuestionSerializer, AdminQuestionSerializer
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

class QuestionListView(generics.ListCreateAPIView):
    serializer_class = QuestionSerializer

    def get_queryset(self):
        queryset = Question.objects.all()
        chapter_id = self.request.query_params.get('chapter_id')
        if chapter_id:
            queryset = queryset.filter(chapter_id=chapter_id)
        return queryset

    def get_serializer_class(self):
        # Use Admin serializer which includes correct_answer and explanation for POST/PUT
        if self.request.method in ['POST', 'PUT', 'PATCH']:
            return AdminQuestionSerializer
        return QuestionSerializer

class QuestionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = AdminQuestionSerializer

class CombinedQuestionListView(generics.ListAPIView):
    serializer_class = QuestionSerializer

    def get_queryset(self):
        level_id = self.request.query_params.get('level_id')
        if level_id:
            # Get all questions for chapters in this level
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

        return Response({
            'score': score,
            'total': total_questions,
            'correct_answers': correct_answers_dict,
            'explanations': explanations_dict
        })
