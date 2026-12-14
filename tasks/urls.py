from django.urls import path
from rest_framework_simplejwt.views import(TokenObtainPairView,TokenRefreshView)
from .views import *

urlpatterns = [
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',TokenObtainPairView.as_view(),name='login'),
    path('token/refresh/',TokenRefreshView.as_view(),name='token-refresh'),
    path('tasks/',TaskCreateAPIView.as_view(),name='task_create'),
    path('tasks/<int:pk>/',TaskDetailAPIView.as_view(),name='task_update')
]
