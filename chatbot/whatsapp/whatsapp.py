import pyautogui
import pyperclip
import time
from chatbot.config import MY_NAME,CHROME_ICON,CHAT_START,CHAT_END,MESSAGE_BOX,DESELECT,POLLING_DELAY

class WhatsApp:

    def open_whatsapp(self):
        pyautogui.click(*CHROME_ICON)
        time.sleep(POLLING_DELAY)

    def copy_chat(self):
        pyautogui.moveTo(CHAT_START)
        pyautogui.dragTo(CHAT_END[0],CHAT_END[1],duration=1,button="left")      # Using CHAT_END[0],CHAT_END[1], because dragTo() expects separate x/y arguments (or explicit unpacking).

        pyautogui.hotkey('ctrl','c') 
        time.sleep(POLLING_DELAY)

        chatHistory = pyperclip.paste()

        pyautogui.click(DESELECT)

        return chatHistory 

    def send_message(self,text):

            pyperclip.copy(text)

            pyautogui.click(MESSAGE_BOX)
            time.sleep(POLLING_DELAY)

            pyautogui.hotkey('ctrl','v')
            time.sleep(POLLING_DELAY)

            pyautogui.press('enter')
