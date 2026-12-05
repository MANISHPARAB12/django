from django.shortcuts import render, redirect
from .models import Product

def index(request):
    items = Product.objects.all()
    return render(request, "admin.html", {"items": items})

def add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        description = request.POST.get("description")

        item = Product(name=name, price=price, description=description)
        item.save()
        return redirect('index')

    return render(request, "admin.html")

def update(request, id):
    get_product = Product.objects.get(id=id)

    if request.method == "POST":
        get_product.name = request.POST.get('name')
        get_product.price = request.POST.get('price')
        get_product.description = request.POST.get('description')
        get_product.save()
        return redirect('index')

    return render(request, "admin.html", {"item": get_product})

def delete(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('index')
