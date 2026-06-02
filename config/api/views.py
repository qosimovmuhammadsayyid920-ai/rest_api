from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer, StudentAdminSerializer

class CourseAPIView(ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_queryset(self):
        course_id = self.kwargs.get('pk')
        if course_id:
            return self.queryset.filter(course_id=course_id)
        return self.queryset.all()
 
class CourseRetrieveAPIViews(RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    lookup_field = 'pk'
    lookup_url_kwarg = 'id'

class StudentAPIView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return StudentAdminSerializer
        return self.serializer_class
    
    def get_queryset(self):
        grade_id = self.kwargs.get('grade_id')
        if grade_id:
            return self.queryset.filter(grade_id=grade_id)
        return self.queryset.all()
    

class StudentRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    lookup_field = 'pk'
    lookup_url_kwarg = 'id'