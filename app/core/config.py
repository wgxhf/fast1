from dotenv import load_dotenv
import os
from pathlib import Path

# 🔥 强制指定 .env 路径（关键）
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    BASE_URL = os.getenv("OPENAI_BASE_URL")
    MODEL_NAME = os.getenv("MODEL_NAME")
    REDIS_URL = os.getenv("REDIS_URL")

settings = Settings()

# 🔥 调试用（可以临时加）
print("KEY:", settings.OPENAI_API_KEY)