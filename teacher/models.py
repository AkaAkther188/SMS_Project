from django.db import models

# Create your models here.
from myadmin.models import Course
from authentications.models import UserProfile

class Teacher(models.Model):
    user = models.OneToOneField(UserProfile,on_delete=models.CASCADE,blank=True,null=True,related_name='teacher')
    designation=models.CharField(max_length=200, blank=True,null=True)
    course= models.ForeignKey(Course,on_delete=models.SET_NULL, blank=True, null=True)
    def __str__(self):
        return self.user.user.email if self.user else "No User"