from rest_framework import serializers
from .models import Faculty, Level, Chapter, Question, WrongAnswer, ShortcutSheet

class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = '__all__'

class LevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Level
        fields = '__all__'

class ChapterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = '__all__'

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'chapter', 'question_text', 'option_a', 'option_b', 'option_c', 'option_d']

class AdminQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'

class QuestionWithAnswerSerializer(serializers.ModelSerializer):
    chapter_name = serializers.SerializerMethodField()

    def get_chapter_name(self, obj):
        return obj.chapter.name

    class Meta:
        model = Question
        fields = ['id', 'chapter', 'chapter_name', 'question_text',
                  'option_a', 'option_b', 'option_c', 'option_d', 'correct_answer', 'explanation']


class WrongAnswerSerializer(serializers.ModelSerializer):
    question = QuestionWithAnswerSerializer()

    class Meta:
        model = WrongAnswer
        fields = ['id', 'question', 'wrong_count', 'last_attempted', 'notes']


class ShortcutSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShortcutSheet
        fields = ['id', 'level', 'title', 'source_url', 'data', 'created_at']
