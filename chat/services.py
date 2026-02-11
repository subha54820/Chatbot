from abc import ABC, abstractmethod
import random
import os
# from google.cloud import dialogflow_v2 as dialogflow
# import openai

class IChatService(ABC):
    @abstractmethod
    def get_response(self, text, session_id=None):
        pass

class MockChatService(IChatService):
    def get_response(self, text, session_id=None):
        text = text.lower()
        if "hello" in text or "hi" in text:
            return "Hello! How can I help you today?"
        elif "help" in text:
            return "I am a chatbot. You can ask me questions or just chat!"
        elif "bye" in text:
            return "Goodbye! Have a great day."
        else:
            return f"I heard you say: '{text}'. I'm still learning!"

class DialogflowChatService(IChatService):
    def __init__(self, project_id=None):
        self.project_id = project_id or os.getenv("DIALOGFLOW_PROJECT_ID")
        
    def get_response(self, text, session_id=None):
        # Placeholder for actual Dialogflow implementation
        # session_client = dialogflow.SessionsClient()
        # session = session_client.session_path(self.project_id, session_id)
        # text_input = dialogflow.TextInput(text=text, language_code="en")
        # query_input = dialogflow.QueryInput(text=text_input)
        # response = session_client.detect_intent(request={"session": session, "query_input": query_input})
        # return response.query_result.fulfillment_text
        return "Dialogflow service not fully configured (needs credentials)."

class OpenAIChatService(IChatService):
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

    def get_response(self, text, session_id=None):
        # Placeholder for OpenAI implementation
        return "OpenAI service not fully configured (needs API key)."

class ChatServiceFactory:
    @staticmethod
    def get_service():
        # Logic to return the appropriate service based on settings or env vars
        # For now, defaulting to MockService
        return MockChatService()
