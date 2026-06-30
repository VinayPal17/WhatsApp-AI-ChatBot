import time
from chatbot.config import POLLING_DELAY

class ChatState:

    def __init__(self):
        self.lastProcessedMessage = None

    def is_new_chat(self,message):

        if  message == self.lastProcessedMessage:
            time.sleep(POLLING_DELAY)
            return False

        self.lastProcessedMessage = message

        return True

            
