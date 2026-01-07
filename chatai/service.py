# chatbot/ai_service.py
# from google import genai
from django.conf import settings
import time


class GoogleAIService:
    def __init__(self):
        # Settings dan API kalitini olamiz
        self.api_key = getattr(settings, 'GOOGLE_API_KEY', '')
        self.model_name = "gemini-2.5-flash"  # ✅ SIZ TEST QILGAN MODEL

    def get_response(self, user_message, chat_history=None):
        """
        AI dan javob olish - TEMPORARY MOCK
        """
        try:
            start_time = time.time()

            # Mock response for now
            response_text = f"🤖 AI hozircha ishlamayapti. Sizning xabaringiz: '{user_message}'\n\n" \
                           "Iltimos, keyinroq urinib ko'ring yoki administrator bilan bog'laning."

            # Vaqtni hisoblaymiz
            response_time = time.time() - start_time

            return {
                'success': True,
                'response': response_text,
                'response_time': round(response_time, 2),
                'model': 'mock'
            }

        except Exception as e:
            return {
                'success': False,
                'response': f"❌ AI xatosi: {str(e)}",
                'response_time': 0,
                'model': None
            }




