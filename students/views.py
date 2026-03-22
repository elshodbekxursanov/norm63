from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def student_list(request):

    students = Student.objects.all()


    students_over_20 = Student.objects.filter(age__gt=20)

    python_students = Student.objects.filter(course="Python")

    ali_students = Student.objects.filter(name__icontains="ali")

    last_5_students = Student.objects.order_by('-id')[:5]

    context = {
        'students': students,
        'students_over_20': students_over_20,
        'python_students': python_students,
        'ali_students': ali_students,
        'last_5_students': last_5_students,
    }

    return render(request, 'students/student_list.html', context)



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


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})