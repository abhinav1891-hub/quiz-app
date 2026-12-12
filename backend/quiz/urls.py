from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health),
    path("generate-quiz/", views.generate_quiz_view),
]