"""
URL configuration for WebProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    
    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),

   
    path('login/', views.login_user, name="login"),
    path('register/', views.register_user, name="register"),
    path('logout/', views.logout_user, name="logout"),

   
    path('quizzes/', views.quiz_list, name="quiz_list"),
    path('quiz/<int:id>/', views.quiz_detail, name="quiz_detail"),
    path('quiz/<int:id>/submit/', views.submit_quiz, name="submit_quiz"),

    
    path('question/add/', views.add_question, name="add_question"),
    path('question/<int:id>/edit/', views.edit_question, name="edit_question"),
    # path('question/<int:id>/delete/', views.delete_question, name="delete_question"),
]
