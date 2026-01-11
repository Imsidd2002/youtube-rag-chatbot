import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# API Keys
NOMIC_API_KEY = os.getenv("NOMIC_API_KEY")

if not NOMIC_API_KEY:
    raise RuntimeError("NOMIC_API_KEY is not set in environment variables")
