from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def test(request):
    
    student=[
  { "id": 1, "name": "Aarav Sharma", "grade": 10, "age": 15 },
  { "id": 2, "name": "Mia Patel", "grade": 9, "age": 14 },
  { "id": 3, "name": "Liam Chen", "grade": 11, "age": 16 },
  { "id": 4, "name": "Sophia Garcia", "grade": 10, "age": 15 },
  { "id": 5, "name": "Noah Williams", "grade": 12, "age": 17 },
  { "id": 6, "name": "Ananya Iyer", "grade": 8, "age": 13 },
  { "id": 7, "name": "Lucas Rossi", "grade": 11, "age": 16 },
  { "id": 8, "name": "Zoe Kim", "grade": 9, "age": 14 },
  { "id": 9, "name": "Ethan Brown", "grade": 12, "age": 17 },
  { "id": 10, "name": "Maya Nair", "grade": 10, "age": 15 }
]
    return render(request, "test.html",{"student": student})



def Product(request):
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