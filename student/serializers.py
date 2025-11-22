from rest_framework import serializers
from .models import Student
from authentications.models import UserProfile
from django.contrib.auth import get_user_model
from authentications.serializers import UserProfileSerializer
from myadmin.serializers import CourseSerializer
from myadmin.models import Course

User = get_user_model()

class StudentSerializer(serializers.ModelSerializer):
    # Input fields
    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)
    phone_number = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)
    profile_picture = serializers.ImageField(write_only=True, required=False)

    # Nested output
    user = UserProfileSerializer(read_only=True)
    course = CourseSerializer(read_only=True)

    # Write-only course_id for assignment
    course_id = serializers.PrimaryKeyRelatedField(
        source='course',
        queryset=Course.objects.all(),
        write_only=True,
        
    )

    class Meta:
        model = Student
        fields = [
            "id", "user", "first_name", "last_name", "phone_number",
            "email", "profile_picture",
            "roll_no", "course", "course_id"
        ]

    def create(self, validated_data):
        first_name = validated_data.pop("first_name")
        last_name = validated_data.pop("last_name")
        phone_number = validated_data.pop("phone_number")
        email = validated_data.pop("email")
        profile_picture = validated_data.pop("profile_picture", None)
        roll_no = validated_data.pop("roll_no")
        course = validated_data.pop("course")

        # Create User
        user = User.objects.create_user(
            email=email,
            password=roll_no,
            role='student'
        )

        # Create UserProfile
        profile = UserProfile.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            profile_picture=profile_picture
        )

        # Create Student
        student = Student.objects.create(
            user=profile,
            roll_no=roll_no,
            course=course
        )

        return student
    
    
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
