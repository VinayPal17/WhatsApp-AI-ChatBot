from chatbot.config import MY_NAME
from chatbot.whatsapp.whatsapp import WhatsApp
from chatbot.whatsapp.parser import ChatParser
from chatbot.memory.state import ChatState
from chatbot.ai.gemini import GeminiAI

whatsapp = WhatsApp()
parser = ChatParser()
state = ChatState()
ai = GeminiAI()

whatsapp.open_whatsapp()

while True:

    chatHistory = whatsapp.copy_chat()

    parsedLastMessage = parser.parse_last_message(chat_log=chatHistory)

    if not state.is_new_chat(parsedLastMessage):
        continue

    print(repr(parsedLastMessage["sender"]))

    if parsedLastMessage["sender"] == MY_NAME:
        continue

    replyMsg = ai.generate_reply(chatHistory)

    whatsapp.send_message(replyMsg)
