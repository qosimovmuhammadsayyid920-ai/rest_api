from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from django.forms.models import model_to_dict
from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer

class CourseAPIView(APIView):
    def get(self, request: Request, id: int = None):
        if not id:
            courses = Course.objects.all()
            return Response(CourseSerializer(courses, many=True,).data)
        else:
            course = get_object_or_404(Course, id=id)
            return Response(CourseSerializer(course).data)
        
    def post(self, request: Request, id: int = None):
        if id:
            return Response({'message': 'Method POST not Allowed!'}, status=405)
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = Course.objects.create(**serializer.validated_data)
        return Response(CourseSerializer(course).data)
        
    def put(self, request: Request, id: int = None):
        if id:
            course = get_object_or_404(Course, id=id)
            serializer = CourseSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            for field, value in serializer.validated_data.items():
                setattr(course, field, value)
            
            course.save()
            return Response(CourseSerializer(course).data)
        else:
            return Response({'message': 'Method POST not Allowed!!'}, status=405)
        
    def patch(self, request: Request, id: int = None):
        if id:
            course = get_object_or_404(Course, id=id)
            serializer = CourseSerializer(data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)

            for field, value in serializer.validated_data.items():
                setattr(course, field, value)
            
            course.save()
            return Response(CourseSerializer(course).data)
        else:
            return Response({'message': 'Method POST not Allowed!'}, status=405)

    def delete(self, request: Request, id: int = None):
        if id:
            course = get_object_or_404(Course, id=id)
            course.delete()
            return Response({'message': 'Course deleted succesfull'}, status=204)
        else:
            return Response({'message': 'Method DELETE not allowed!'})


class StudentAPIView(APIView):
    def get(self, request: Request, id: int = None):
        if not id:
            students = Student.objects.all()
            return Response(StudentSerializer(students, many=True).data)
        else:
            student = get_object_or_404(Student, id=id)
            return Response(StudentSerializer(student).data)

    def post(self, request: Request, id: int = None):
        if not  id:
            return Response({'message': 'Method POST not allowed!'}, status=405)
        serializer = StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=405)
        student = Student.objects.create(**serializer.validated_data)
        return Response(StudentSerializer(student).data)

    def put(self, request: Request, id: int = None):
        if id:
            student = get_object_or_404(Student, id=id)
            serializer = StudentSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            for field, value in serializer.validated_data.items():
                setattr(student, field, value)
            student.save()
            return Response(StudentSerializer(student).data)
        else:
            return Response({'message': 'Method PUT not allowed!'}, status=405)
        
    def patch(self, request: Request, id: int = None):
        if id:
            student = get_object_or_404(Student, id=id)
            serializer = StudentSerializer(data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            for field, value in serializer.validated_data.items():
                setattr(student, field, value)
            student.save()
            return Response(StudentSerializer(student).data)
        else:
            return Response({'message': 'Method PATCH not allowed!'}, status=405)
        
    def delete(self, request: Request, id: int = None):
        if id:
            student = get_object_or_404(Student, id=id)
            student.delete()
            return Response({'message': 'Student delete succesfully!'}, status=204)
        else:
            return Response({'message': 'Method DELETE not allowed!'}, status=405)