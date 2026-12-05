from django.shortcuts import render

STUDENTS = [
    {"id": 1, "roll_no": "CS101", "name": "Aarav Sharma", "course": "Computer Science", "email": "aarav@example.com"},
    {"id": 2, "roll_no": "IT102", "name": "Priya Patel", "course": "Information Technology", "email": "priya@example.com"},
    {"id": 3, "roll_no": "EC103", "name": "Rohan Verma", "course": "Electronics", "email": "rohan@example.com"},
]

TEACHERS = [
    {"id": 1, "name": "Dr. Meera Nair", "course": "Computer Science"},
    {"id": 2, "name": "Prof. Vikram Joshi", "course": "Information Technology"},
]

def dashboard(request):
    context = {
        'students': STUDENTS,
        'teachers': TEACHERS,
    }
    return render(request, 'Dashboard.html', context)

def student_view(request):
    return render(request, 'Student.html', {'students': STUDENTS})

def teacher_view(request):
    return render(request, 'Teacher.html', {'teachers': TEACHERS})
