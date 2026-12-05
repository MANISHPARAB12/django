from django.shortcuts import render, redirect
from .models import Student

def index(request):
    students = Student.objects.all()
    return render(request, "index.html", {"students": students})

def add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        address = request.POST.get("address")

        stu = Student(name=name, age=age, address=address)
        stu.save()
        return redirect('index')

    # Added this back so the blank form loads on GET requests
    return render(request, "Student.html")

def update(request, id):
    get_student = Student.objects.get(id=id)

    if request.method == "POST":
        get_student.name = request.POST.get('name')
        get_student.age = request.POST.get('age')
        get_student.address = request.POST.get('address')
        get_student.save()
        return redirect('index')

    # Passed {"student": get_student} so the form displays the existing data
    return render(request, "Student.html", {"stu": get_student})

