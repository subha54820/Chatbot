from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Conversation, Message
from .services import ChatServiceFactory

class ChatView(APIView):
    def get(self, request):
        return render(request, 'chat/index.html')

class ChatAPIView(APIView):
    def post(self, request):
        try:
            user_message_text = request.data.get('message')
            session_id = request.data.get('session_id')

            if not user_message_text:
                return Response(
                    {"error": "Message content is required"}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Retrieve or create conversation
            if session_id:
                try:
                    conversation = Conversation.objects.get(id=session_id)
                except Conversation.DoesNotExist:
                    # Fallback to creating a new one if ID is invalid
                    conversation = Conversation.objects.create()
            else:
                conversation = Conversation.objects.create()

            # Save User Message
            user_msg = Message.objects.create(
                conversation=conversation,
                sender=Message.SENDER_USER,
                text=user_message_text
            )

            # Get Bot Response
            chat_service = ChatServiceFactory.get_service()
            try:
                bot_response_text = chat_service.get_response(user_message_text)
            except Exception as e:
                # Log the error (print for now in dev)
                print(f"Error getting bot response: {e}")
                return Response(
                    {"error": "Failed to generate response from chat service"},
                    status=status.HTTP_503_SERVICE_UNAVAILABLE
                )

            # Save Bot Message
            bot_msg = Message.objects.create(
                conversation=conversation,
                sender=Message.SENDER_BOT,
                text=bot_response_text
            )

            # Serialize Response
            response_data = {
                "response": bot_response_text,
                "session_id": conversation.id,
                "user_message_id": user_msg.id,
                "bot_message_id": bot_msg.id
            }

            return Response(response_data, status=status.HTTP_200_OK)

        except Exception as e:
            # Catch-all for unexpected errors
            print(f"Unexpected error in ChatAPIView: {e}")
            return Response(
                {"error": "An unexpected error occurred"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
