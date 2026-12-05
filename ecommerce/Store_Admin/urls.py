from django.urls import path
from .views import add, index, update,delete

urlpatterns = [
    path('', index, name='index'),
    path('add_product/', add, name='add'),
    path('update/<int:id>/', update, name='update'),
    path('delete/<int:id>/', delete, name='delete'),

]
