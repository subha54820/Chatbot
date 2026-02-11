from django.urls import path
from .views import ChatView, ChatAPIView

urlpatterns = [
    path('', ChatView.as_view(), name='chat-index'),
    path('api/chat/', ChatAPIView.as_view(), name='chat-api'),
]
