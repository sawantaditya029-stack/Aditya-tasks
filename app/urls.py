from django.urls import path
from . import views

urlpatterns = [

    path('quizzes/', views.quiz_list, name="quiz_list"),

    path('quiz/<int:id>/', views.quiz_detail, name="quiz_detail"),

    path('question/add/', views.add_question, name="add_question"),

    path('question/edit/<int:id>/', views.edit_question, name="edit_question"),

    path('question/delete/<int:id>/', views.delete_question, name="delete_question"),

    path('quiz/<int:id>/take/', views.take_quiz, name="take_quiz"),

    path('quiz/<int:id>/submit/', views.submit_quiz, name="submit_quiz"),
]
