from django.shortcuts import render
from rest_framework import generics
from tasks.serializers import TaskSerializers
from .models import *

class TaskCreateAPIView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializers
class TaskDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Task.objects.all()
    serializer_class = TaskSerializers
    