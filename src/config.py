import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env from root directory
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path, override=True)


# Read API key safely
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if OPENAI_API_KEY is None:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

# Strip hidden whitespace
OPENAI_API_KEY = OPENAI_API_KEY.strip()

MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

DATA_PATH = "data/hotel_db.json"

# Debug print
print("Loaded API key length:", len(OPENAI_API_KEY))
print("Model:", MODEL_NAME)
