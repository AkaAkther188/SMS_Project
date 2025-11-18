from django.shortcuts import render

# Create your views here.
from .serializers import TeacherSerializer
from .models import Teacher
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from  django.contrib.auth import get_user_model

User = get_user_model()

@api_view(["GET", "POST"])
#@permission_classes([IsAuthenticated])
def teacher_list(request):
    if request.method=="GET":
       course = Teacher.objects.all()
       serializer= TeacherSerializer(course, many=True)
       return Response(serializer.data, status=200)
    if request.method=="POST":
        
        email = request.data.get("email")
        user_email= User.objects.filter(email=email).first()
        if user_email:
            return Response({"message": "This email is already exist"}, status=400)
        
        serializer= TeacherSerializer(data=request.data)
        if serializer.is_valid():
           serializer.save()
           context={
               "mmessage": "Teacher Added Successfully",
               "data":serializer.data
           }
           return Response(context, status=201)
    return Response(serializer.errors, status=400)