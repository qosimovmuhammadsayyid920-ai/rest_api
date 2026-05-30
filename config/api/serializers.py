from rest_framework import serializers
from .models import Course

class CourseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(max_length=255)
    duration = serializers.CharField(max_length=255)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)

class StudentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=250)
    phone_number = serializers.CharField(max_length=20)
    age = serializers.IntegerField()
    avatar = serializers.ImageField(allow_null=True, required=False)
    course = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all())
