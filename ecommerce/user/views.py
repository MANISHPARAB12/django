from django.shortcuts import render
from Store_Admin.models import Product  # Replace 'store_admin' with whatever you named your admin app

def user_home(request):
    items = Product.objects.all()
    return render(request, "user.html", {"items": items})
