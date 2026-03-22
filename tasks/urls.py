from django.urls import path, include
from . import views

urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('', views.index, name='index'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('my_tasks/', views.my_tasks, name='my_tasks'),
    path('register/', views.register, name='register'),
    path('create_task/', views.create_task, name='create_task'),
    path('task_delete/<int:pk>/', views.task_delete, name='task_delete'),
    path('accept_bid/<int:bid_id>/', views.accept_bid, name='accept_bid'),
    path('my_work/', views.my_work, name='my_work'),
    path('complete_task/<int:task_id>/', views.complete_task, name='complete_task'),
]
