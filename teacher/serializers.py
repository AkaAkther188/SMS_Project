from rest_framework import serializers
from authentications.serializers import CustomUserSerializer
from authentications.models import UserProfile
from django.contrib.auth import get_user_model
from myadmin.serializers import CourseSerializer
from myadmin.models import Course
from .models import Teacher
import random
from authentications.views import send_mail
User = get_user_model()

def generate_password():
    return str(random.randint(100000, 999999))  

class UserProfileSerializer(serializers.ModelSerializer):
    user = CustomUserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'first_name', 'last_name', 'phone_number', 'profile_picture']


class TeacherSerializer(serializers.ModelSerializer):
    # Input fields
    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)
    phone_number = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)
    profile_picture = serializers.ImageField(write_only=True, required=False)

    # Nested output
    user = UserProfileSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        source='course',
        queryset=Course.objects.all(),
        write_only=True
    )

    class Meta:
        model = Teacher
        fields = [
            "id", "user", "first_name", "last_name", "phone_number",
            "email", "profile_picture",
            "designation", "course", "course_id"
        ]

    def create(self, validated_data):
        first_name = validated_data.pop("first_name")
        last_name = validated_data.pop("last_name")
        phone_number = validated_data.pop("phone_number")
        
        profile_picture = validated_data.pop("profile_picture", None)
        designation = validated_data.pop("designation")
        course = validated_data.pop("course")
        password=generate_password()

        # Create User
        user = User.objects.create_user(
            email=validated_data['email'],
            password=password,
            role=validated_data.get('role', 'teacher')
        )

        # Create UserProfile
        profile = UserProfile.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            profile_picture=profile_picture
        )

        teacher = Teacher.objects.create(user=profile, designation=designation,course=course)
        
        send_mail(validated_data['email'], password)
        return teacher

    def update(self, instance, validated_data):
        # Update related UserProfile fields
        user_profile = instance.user

        user_profile.first_name = validated_data.get('first_name', user_profile.first_name)
        user_profile.last_name = validated_data.get('last_name', user_profile.last_name)
        user_profile.phone_number = validated_data.get('phone_number', user_profile.phone_number)
        user_profile.profile_picture = validated_data.get('profile_picture', user_profile.profile_picture)
        user_profile.save()

        # Update course if provided
        instance.course = validated_data.get('course', instance.course)
        instance.save()

        return instance
    
    