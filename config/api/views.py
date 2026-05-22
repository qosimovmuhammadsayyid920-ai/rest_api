from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from django.forms.models import model_to_dict
from .models import Course, Student

class CourseAPIView(APIView):
    def get(self, request: Request, id: int = None):
        if not id:
            courses = Course.objects.all()
            courses_list = []
            for course in courses:
                courses_list.append(
                    {
                        'id': course.id,
                        'name': course.title
                    }
                )
            return Response(courses_list)
        else:
            course = Course.objects.get(id=id)
            return Response(model_to_dict(course))
        
class StudentAPIView(APIView):
    def get(self, request: Request, id: int = None):
        if not id:
            students = Student.objects.all()
            students_list = []
            for student in students:
                students_list.append(
                    {
                        'id': student.id,
                        'name': student.name
                    }
                )
            return Response(students_list)
        else:
            student = Student.objects.get(id=id)
            return Response(model_to_dict(student, exclude=['avatar']))
        