import os
from dotenv import load_dotenv
from google import genai

class GeminiAI:

    def __init__(self):
        load_dotenv()
        self.client = genai.Client(
            api_key = os.getenv("GEMINI_API_KEY_VPAL")
        )

    def generate_reply(self,chatHistory):

        try:
            response = self.client.models.generate_content(
                model = "gemini-2.5-flash",
                contents = f"""
                You are person named Vinay, a friendly human chatting with a friends or family memebers. who speak hindi as well as english.
                You are from india. You need to analyze chat history, output should be the next chat response (text message only) and respond like Vinay.

                Rules:
                - Reply naturally.
                - Keep responses short.
                - Act like a real person.
                - Do not mention AI.
                - Reply in the same language used by sender.
        
                Message:
                {chatHistory}

                """
            )

            return response.text

        except Exception as e:
            print("Gemini Error:", e)    
            