from django.urls import path
from .views import home
from .views import test
from .views import Product
# from .views import login
# from .views import logout

urlpatterns = [
   path('', home),
   path('test/', test),
   path('product/', Product)
]
