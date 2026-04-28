from django.urls import path
from .views import (
    FacultyListView, FacultyDetailView,
    LevelListView, LevelDetailView,
    ChapterListView, ChapterDetailView,
    QuestionListView, QuestionDetailView,
    CombinedQuestionListView,
    SubmitAttemptView
)

urlpatterns = [
    path('faculties/', FacultyListView.as_view(), name='faculty-list'),
    path('faculties/<int:pk>/', FacultyDetailView.as_view(), name='faculty-detail'),
    path('levels/', LevelListView.as_view(), name='level-list'),
    path('levels/<int:pk>/', LevelDetailView.as_view(), name='level-detail'),
    path('chapters/', ChapterListView.as_view(), name='chapter-list'),
    path('chapters/<int:pk>/', ChapterDetailView.as_view(), name='chapter-detail'),
    path('questions/', QuestionListView.as_view(), name='question-list'),
    path('questions/<int:pk>/', QuestionDetailView.as_view(), name='question-detail'),
    path('questions/combined/', CombinedQuestionListView.as_view(), name='combined-question-list'),
    path('submit-attempt/', SubmitAttemptView.as_view(), name='submit-attempt'),
]
