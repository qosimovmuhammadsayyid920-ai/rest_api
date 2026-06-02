from django.urls import path
from .views import CourseAPIView, CourseRetrieveAPIViews, StudentAPIView, StudentRetrieveAPIView

urlpatterns = [
    path('courses/', CourseAPIView.as_view()),
    path('students/courses/<int:course_id>/', CourseAPIView.as_view()),
    path('courses/<int:id>/', CourseRetrieveAPIViews.as_view()),
    path('students/', StudentAPIView.as_view()),
    path('students/<int:id>/', StudentRetrieveAPIView.as_view())
]