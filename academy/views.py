
from django.shortcuts import get_object_or_404, render, redirect
from .models import *
from django.contrib.auth.decorators import login_required
from .forms import StudentForm


def home(request):
    context = {
        'total_courses': Course.objects.all().count(),
        'total_trainers': Trainer.objects.all().count(),
        'total_students': Student.objects.all().count(),
    }    
    return render(request, 'home.html', context)
    

def courses(request):
    courses = Course.objects.all()
    context = {
        'courses' : courses
    }
    return render(request, 'courses.html', context)
 
def trainers(request):
    trainers = Trainer.objects.all()
    context = {
        'trainers' : trainers
    }
    return render(request, 'trainers.html', context)

@login_required
def students(request):
    students = Student.objects.all() 
    context = {
        'students' : students
    }
    return render(request, 'students.html', context)


# CRUD 
def student_detail(request, pk):
    student = get_object_or_404(Student, id=pk)
    context = {
        'student' : student
    }
    return render(request, 'student_detail.html', context)


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            print(form.errors)
        return redirect('students')    
    form = StudentForm()    
    return render(request, 'student_form.html', {'form': form})



def student_update(request, pk):
    student = get_object_or_404(Student, id=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('students')
    return render(request, 'student_form.html', {'form': form})



def student_delete(request, pk):
    student = get_object_or_404(Student, id=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('students')
    return render(request, 'student_confirm_delete.html', {'student': student})