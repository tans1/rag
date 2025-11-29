from langchain_community.chat_message_histories import RedisChatMessageHistory
from dotenv import load_dotenv
import os

load_dotenv()

class RedisChatHistory(RedisChatMessageHistory):
    max_messages = 10
    ttl_seconds = 86400  # 24 hours
    
    def add_message(self, message):
        super().add_message(message)

        # trim history to last N messages
        self.redis_client.ltrim(self.key, -self.max_messages, -1)

        # set TTL
        self.redis_client.expire(self.key, self.ttl_seconds)



def get_memory(session_id: str):
    REDIS_URL = os.getenv("REDIS_URL")
    return RedisChatHistory(
        session_id = session_id,
        url = REDIS_URL
    )
