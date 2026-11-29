from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentRegistrationForm
from django.contrib import messages


def student_home(request):
    students = Student.objects.all()

    context = { 
        'students': students
    }

    return render(request, 'students/student_home.html', context)

def student_register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student Registered Successfully!')
            return redirect('student_home')

    else:
        form = StudentRegistrationForm()

    return render(request, 'students/student_register.html', {'form': form})        