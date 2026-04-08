import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "https://your-domain.com") + WEBHOOK_PATH
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

