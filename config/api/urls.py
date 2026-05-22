from django.urls import path
from .views import CourseAPIView, StudentAPIView

urlpatterns = [
    path('courses/', CourseAPIView.as_view()),
    path('courses/<int:id>/', CourseAPIView.as_view()),
    path('students/', StudentAPIView.as_view()),
    path('students/<int:id>/', StudentAPIView.as_view())
]