from django.urls import path
from .views import TestAPI, ResumeUploadAPI, JobUploadAPI, MatchAPI, match_latest

urlpatterns = [
    path('test/', TestAPI.as_view()),
    path('upload/', ResumeUploadAPI.as_view()),
    path('job/', JobUploadAPI.as_view()),
    path('match/', MatchAPI.as_view()),
    path('match-latest/', match_latest),
]
