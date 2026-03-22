from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# LIST
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


# CREATE
def student_create(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            email=request.POST.get('email'),
            course=request.POST.get('course')
        )
        return redirect('student_list')

    return render(request, 'students/student_form.html')


# UPDATE
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.save()

        return redirect('student_list')

    return render(request, 'students/student_form.html', {'student': student})