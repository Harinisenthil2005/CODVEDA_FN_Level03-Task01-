from django.urls import path
from .views import *

urlpatterns = [
    path('', task_list, name='tasks'),
    path('create/', create_task, name='create'),
    path('update/<int:pk>/', update_task, name='update'),
    path('delete/<int:pk>/', delete_task, name='delete'),
]