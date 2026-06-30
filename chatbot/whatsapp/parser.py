import re

class ChatParser:

    def parse_last_message(self,chat_log):

        lastMsg = chat_log.strip().split("\n")[-1]
        pattern = r"\[(.*?)\]\s(.*?):\s(.*)"

        match = re.match(pattern,lastMsg)
        if not match:
            return None

        timestamp = match.group(1)
        sender = match.group(2)
        sender = sender.replace("\u3164","")
        message = match.group(3).strip()

        return {
            "timestamp" : timestamp,
            "sender" : sender, 
            "message" : message 
        }    


