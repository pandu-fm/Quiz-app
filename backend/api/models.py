from django.db import models
from django.contrib.auth.models import User

class Faculty(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Level(models.Model):
    name = models.CharField(max_length=100)
    faculty = models.ForeignKey(Faculty, related_name='levels', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.faculty.name})"

class Chapter(models.Model):
    name = models.CharField(max_length=255)
    level = models.ForeignKey(Level, related_name='chapters', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - {self.level.name}"

class Question(models.Model):
    ANSWER_CHOICES = [
        ('A', 'Option A'),
        ('B', 'Option B'),
        ('C', 'Option C'),
        ('D', 'Option D'),
    ]

    chapter = models.ForeignKey(Chapter, related_name='questions', on_delete=models.CASCADE)
    question_text = models.TextField()
    option_a = models.CharField(max_length=500)
    option_b = models.CharField(max_length=500)
    option_c = models.CharField(max_length=500)
    option_d = models.CharField(max_length=500)
    correct_answer = models.CharField(max_length=1, choices=ANSWER_CHOICES)
    explanation = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.question_text[:50]

class UserAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    level = models.ForeignKey(Level, related_name='attempts', on_delete=models.CASCADE)
    score = models.IntegerField()
    total_questions = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attempt on {self.level.name} - Score: {self.score}/{self.total_questions}"


class ShortcutSheet(models.Model):
    level      = models.ForeignKey(Level, related_name='shortcut_sheets', on_delete=models.CASCADE, null=True, blank=True)
    title      = models.CharField(max_length=255)
    source_url = models.URLField(blank=True, default='')
    # list of { category, shortcuts: [{keys, description}] }
    data       = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class WrongAnswer(models.Model):
    session_id = models.CharField(max_length=64, db_index=True)
    question = models.ForeignKey(Question, related_name='wrong_answers', on_delete=models.CASCADE)
    wrong_count = models.IntegerField(default=0)
    last_attempted = models.DateTimeField(auto_now=True)

    notes = models.TextField(blank=True, default='')

    class Meta:
        unique_together = ('session_id', 'question')

    def __str__(self):
        return f"session={self.session_id[:8]} q={self.question_id} count={self.wrong_count}"
