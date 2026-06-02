from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-pk']
        
class Student(models.Model):
    name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=20, default='+998')
    age = models.IntegerField()
    grade = models.IntegerField(default=0)
    avatar = models.ImageField(upload_to='image/', null=True, blank=True)
    user = models.OneToOneField(User, on_delete=models.SET_NULL, blank=True, null=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name