from django.urls import path
from .views import add,index,update

urlpatterns = [
    path('', index, name='index'),
    path('add_student', add, name='add'),
    path('update/<int:id>/', update, name='update'),
]
