from django.urls import path
from .views import *

urlpatterns = [
    path('tasks/',TaskCreateAPIView.as_view(),name='task_create'),
    path('tasks/<int:pk>/',TaskDetailAPIView.as_view(),name='task_update')
]
