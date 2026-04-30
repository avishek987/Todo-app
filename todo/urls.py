from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('complete/<int:task_id>/', views.complete_task),
    path('delete/<int:task_id>/', views.delete_task),
]