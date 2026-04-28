from django.contrib import admin
from .models import Faculty, Level, Chapter, Question, UserAttempt

admin.site.register(Faculty)
admin.site.register(Level)
admin.site.register(Chapter)
admin.site.register(Question)
admin.site.register(UserAttempt)
