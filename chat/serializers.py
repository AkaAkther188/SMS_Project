from rest_framework import serializers
from .models import ChatHistory, ChatRoom

class ChatRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model=ChatRoom
        fields=["id","conversations_id","participant","creat_at"]
        
class ChatHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatHistory
        fields = ["id", "chat_room", "content", "sender", "creat_at"]