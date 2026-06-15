from django.shortcuts import render
from students.models import Student
from .services import evaluate_student_load

def home(request):
    rut = request.GET.get('rut')
    if rut:
        return student_advising(request, rut)
    return render(request, 'advising/home.html')


def student_advising(request, rut):
    context = evaluate_student_load(rut)
    return render(request, 'advising/student_advising.html', context)
