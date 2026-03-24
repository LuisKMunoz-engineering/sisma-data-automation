from dotenv import load_dotenv
import os

load_dotenv("config/.env")

print(os.getenv("USER"))