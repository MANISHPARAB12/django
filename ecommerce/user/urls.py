from django.urls import path
from .views import user_home

urlpatterns = [
    path('user/', user_home, name='user_home'),
]
