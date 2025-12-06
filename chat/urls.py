from django.urls import path
from . import views

urlpatterns = [
    path("create/",views.chat_room_view)
]