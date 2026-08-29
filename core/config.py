import os
import sys
from dotenv import load_dotenv
from google import genai

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

load_dotenv(override=True) # WAJIB override=True agar .env menimpa env var Windows yang basi

API_KEY = (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("GENAI_API_KEY") or "").strip()
if not API_KEY:
    print("ERROR: API KEY belum diset di file .env")
    sys.exit(1)

# Sinkronkan environment variable agar SDK Google tidak membaca sisa env var lama
os.environ["GOOGLE_API_KEY"] = API_KEY
if "GEMINI_API_KEY" in os.environ:
    del os.environ["GEMINI_API_KEY"]

# Client utama untuk Chat (JARVIS)
client = genai.Client(api_key=API_KEY)
CHAT_MODEL = "gemini-flash-lite-latest"  # Model cepat, stabil, kuota melimpah

# Client khusus untuk Vision & Analisa Data Berat
# Bisa dipisah API Key-nya nanti kalau mau limit kuotanya beda
VISION_API_KEY = os.getenv("VISION_API_KEY", API_KEY).strip()
vision_client = genai.Client(api_key=VISION_API_KEY)
VISION_MODEL = "gemini-flash-lite-latest" # Model vision cepat dan hemat kuota

from pathlib import Path

# Direktori utama memori dan file aman (Gunakan folder project saat ini secara absolut)
BASE_DIR = str(Path(__file__).resolve().parent.parent)
os.makedirs(BASE_DIR, exist_ok=True)
