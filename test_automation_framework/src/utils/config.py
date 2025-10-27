import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
    API_URL  = os.getenv("API_URL",  "http://localhost:8000")
    USER     = os.getenv("USER_EMAIL", "demo@example.com")
    PASS     = os.getenv("USER_PASS",  "demo123")
