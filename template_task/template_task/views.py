from django.http import HttpResponse
from django.shortcuts import render

def Home(request):
    return HttpResponse("hello world")

def product(request):
    products = [
            {"name": "Wireless Mechanical Keyboard", "price": 4500, "category": "Electronics", "in_stock": True},
            {"name": "Ergonomic Office Chair", "price": 12999, "category": "Furniture", "in_stock": True},
            {"name": "Stainless Steel Water Bottle", "price": 799, "category": "Home & Kitchen", "in_stock": True},
            {"name": "Noise-Cancelling Headphones", "price": 8499, "category": "Electronics", "in_stock": False},
            {"name": "Cotton Crewneck T-Shirt", "price": 599, "category": "Apparel", "in_stock": True},
            {"name": "Running Shoes", "price": 3299, "category": "Footwear", "in_stock": True},
            {"name": "Ceramic Coffee Mug", "price": 349, "category": "Home & Kitchen", "in_stock": False},
            {"name": "USB-C Fast Charger", "price": 1299, "category": "Accessories", "in_stock": True},
            {"name": "Yoga Mat (6mm)", "price": 999, "category": "Fitness", "in_stock": True},
            {"name": "Leather Laptop Sleeve", "price": 1899, "category": "Accessories", "in_stock": False},
        ]

    return render(request,"product.html",{"products":products})


def result(request):

    student = {
        "roll_no": 101,
        "name": "Rahul Sharma",
        "class": "BCA",
        "semester": 5
    }

    subjects = [
        {"name": "English", "marks": 85, "max_marks": 100},
        {"name": "Mathematics", "marks": 92, "max_marks": 100},
        {"name": "Science", "marks": 78, "max_marks": 100},
        {"name": "Computer", "marks": 95, "max_marks": 100},
        {"name": "History", "marks": 72, "max_marks": 100}
    ]


    total_marks = 0
    max_total = 0

    for subject in subjects:
        # total_marks = total_marks + subject["marks"]
        total_marks += subject["marks"]
        max_total += subject["max_marks"]
        
    percentage = (total_marks / max_total) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    context = {
        "student": student,
        "subjects": subjects,
        "total_marks": total_marks,
        "max_total": max_total,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    return render(request, "result.html", context)


def employee(request):
    
    employees = [
    {'name': 'Rahul Sharma', 'post': 'Developer', 'salary': 55000, 'email': 'rahul@company.com', 'department': 'IT'},
    {'name': 'Priya Singh', 'post': 'Designer', 'salary': 45000, 'email': 'priya@company.com', 'department': 'IT'},
    {'name': 'Amit Verma', 'post': 'Team Lead', 'salary': 75000, 'email': 'amit@company.com', 'department': 'IT'},
    {'name': 'Arjun Nair', 'post': 'Developer', 'salary': 52000, 'email': 'arjun@company.com', 'department': 'IT'},

    {'name': 'Neha Gupta', 'post': 'HR Manager', 'salary': 60000, 'email': 'neha@company.com', 'department': 'HR'},
    {'name': 'Rohit Kumar', 'post': 'Recruiter', 'salary': 35000, 'email': 'rohit@company.com', 'department': 'HR'},
    {'name': 'Manisha Das', 'post': 'HR Executive', 'salary': 32000, 'email': 'manisha@company.com', 'department': 'HR'},

    {'name': 'Vikash Yadav', 'post': 'Sales Manager', 'salary': 65000, 'email': 'vikash@company.com', 'department': 'Sales'},
    {'name': 'Pooja Mehta', 'post': 'Sales Executive', 'salary': 40000, 'email': 'pooja@company.com', 'department': 'Sales'},
    {'name': 'Anjali Rao', 'post': 'Sales Executive', 'salary': 38000, 'email': 'anjali@company.com', 'department': 'Sales'},

    {'name': 'Suresh Patel', 'post': 'Accountant', 'salary': 50000, 'email': 'suresh@company.com', 'department': 'Finance'},
    {'name': 'Kavita Joshi', 'post': 'Finance Manager', 'salary': 70000, 'email': 'kavita@company.com', 'department': 'Finance'},
]
    # initial value
    departments = {}


    for emp in employees:

        dept = emp['department']

        if dept not in departments:
            departments[dept] = []

        departments[dept].append(emp)

    context = {
        'departments': departments
    }
   
    return render(request,"employee.html",context)