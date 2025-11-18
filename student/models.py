from django.db import models

# Create your models here.
from myadmin.models import Course
from authentications.models import UserProfile

class Student(models.Model):
    user = models.OneToOneField(UserProfile,on_delete=models.CASCADE,blank=True,null=True,related_name='student')
    roll_no=models.CharField(max_length=6)
    course= models.ForeignKey(Course,on_delete=models.RESTRICT, blank=True, null=True)
    def __str__(self):
        return self.user.first_name if self.user else "No User"
    
    