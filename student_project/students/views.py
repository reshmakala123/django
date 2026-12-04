from django.shortcuts import render

def student_list(request):

    students = [
        {'name': 'Anu', 'grade': 'A', 'passed': True},
        {'name': 'Meera', 'grade': 'B', 'passed': True},
        {'name': 'Rahul', 'grade': 'C', 'passed': False},
        {'name': 'Arun', 'grade': 'A+', 'passed': True},
    ]

    return render(request, 'student/students.html', {'students': students})
# Create your views here.
