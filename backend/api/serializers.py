from rest_framework import serializers
from .models import Faculty, Level, Chapter, Question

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

# We need a serializer for when they submit, we can just return a dict, or define a specific serializer.
# I'll just return a dictionary in the view.
