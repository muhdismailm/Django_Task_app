from rest_framework import serializers
from .models import Task
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password


class TaskSerializers(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['owner']

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(
        write_only=True,
        validators=[validate_password]
        )

    class Meta:
        model = User
        fields = ['id','username','email','password']

    def create(self,validate_data):
        user=User.objects.create_user(
            username = validate_data['username'],
            email = validate_data.get('email',''),
            password=validate_data['password']
        )
        return user