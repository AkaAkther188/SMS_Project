from django.shortcuts import render
from .serializers import ChatRoomSerializer, ChatHistorySerializer
from .models import ChatRoom, ChatHistory
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])  # <-- Correct here
def chat_room_view(request):
    if request.method == "GET":
        chat_room = ChatRoom.objects.all()
        serializer = ChatRoomSerializer(chat_room, many=True)
        return Response(serializer.data, status=200)
    
    if request.method == "POST":
        serializer = ChatRoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
