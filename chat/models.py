from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
# Create your models here.
import uuid

class ChatRoom(models.Model):
    conversations_id = models.UUIDField(default=uuid.uuid4, editable=False,unique=True)
    creat_at= models.DateTimeField(auto_now_add=True)
    participant = models.ManyToManyField(User)
    
class ChatHistory(models.Model):
    chat_room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE)
    content=models.TextField()
    sender= models.ForeignKey(User, on_delete=models.CASCADE)
    creat_at= models.DateField(auto_now_add=True)
    
    
