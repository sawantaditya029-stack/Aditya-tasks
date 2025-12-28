from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Quiz, Question, Option
from django.core.mail import send_mail
from django.conf import settings




def home(request):
    return render(request, "website/home.html")

def about(request):
    return render(request, "website/about.html")

def contact(request):
    return render(request, "website/contact.html")


def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")   # ✅ GET EMAIL
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        # create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        # ✅ SEND EMAIL
        send_mail(
            subject="User Registration on Django App",
            message=f"Hello {username},\n\nYour account has been created successfully.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,   # IMPORTANT for debugging
        )

        messages.success(request, "Account created! Please login.")
        return redirect("login")

    return render(request, "website/register.html")



def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login")

    return render(request, "website/login.html")


def logout_user(request):
    logout(request)
    return redirect("home")


def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, "website/quiz_list.html", {"quizzes": quizzes})


def quiz_detail(request, id):
    quiz = get_object_or_404(Quiz, id=id)
    questions = Question.objects.filter(quiz=quiz)
    return render(request, "website/quiz_detail.html", {
        "quiz": quiz,
        "questions": questions
    })


def submit_quiz(request, id):
    quiz = get_object_or_404(Quiz, id=id)
    questions = Question.objects.filter(quiz=quiz)

    score = 0
    total = questions.count()

    for q in questions:
        selected = request.POST.get(str(q.id))
        if selected:
            opt = Option.objects.get(id=selected)
            if opt.is_correct:
                score += 1

    return render(request, "website/result.html", {
        "quiz": quiz,
        "score": score,
        "total": total
    })
 
def add_question(request):
    if request.method == "POST":
        quiz_id = request.POST["quiz"]
        question_text = request.POST["question_text"]

        q = Question.objects.create(
            quiz_id=quiz_id,
            question_text=question_text
        )

        options = [
            request.POST["option1"],
            request.POST["option2"],
            request.POST["option3"],
            request.POST["option4"],
        ]

        correct = int(request.POST["correct_option"])

        for i, text in enumerate(options, start=1):
            Option.objects.create(
                question=q,
                option_text=text,
                is_correct=(i == correct)
            )

        return redirect("quiz_detail", id=quiz_id)

    quizzes = Quiz.objects.all()
    return render(request, "website/add_question.html", {"quizzes": quizzes})

def edit_question(request, id):
    question = get_object_or_404(Question, id=id)
    options = Option.objects.filter(question=question).order_by("id")
    quizzes = Quiz.objects.all()

    if request.method == "POST":
        question.question_text = request.POST.get("question_text")
        question.quiz_id = request.POST.get("quiz")
        question.save()

        correct = int(request.POST["correct_option"])

        for i, opt in enumerate(options, start=1):
            opt.option_text = request.POST.get(f"option{i}")
            opt.is_correct = (i == correct)
            opt.save()

        return redirect("quiz_detail", id=question.quiz.id)

    return render(request, "website/edit_question.html", {
        "question": question,
        "options": options,
        "quizzes": quizzes
    })
    
    
def delete_question(request, id):
    question = get_object_or_404(Question, id=id)
    quiz_id = question.quiz.id
    question.delete()
    return redirect("quiz_detail", id=quiz_id)


 