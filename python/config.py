
import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

load_dotenv(os.path.join(BASE_DIR, ".env"))

FAQ_FILE = os.path.join(
    BASE_DIR,
    "knowledge_base",
    "faq.txt"
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

APP_NAME = "TechStore AI Customer Support"
APP_VERSION = "1.0.0"
