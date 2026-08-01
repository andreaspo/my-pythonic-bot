import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from models import ChatResponse

# Umgebungsvariablen laden
load_dotenv()

# API Key ermitteln (unterstützt GEMINI_API_KEY und GOOGLE_API_KEY)
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

# Google Provider konfigurieren
provider = GoogleProvider(api_key=api_key)

# Gemini 1.5 Flash Modell konfigurieren
model = GoogleModel(
    'gemini-1.5-flash',
    provider=provider,
)

# Agent mit strukturiertem Ausgabetyp initialisieren
agent = Agent(
    model,
    output_type=ChatResponse,
    system_prompt=(
        "Du bist ein hilfreicher, asynchroner Assistent (Gemini-Flow-V5). "
        "Antworte stets präzise, freundlich und hilfsbereit. "
        "Analysiere die Eingabe des Benutzers und bestimme den passenden intent "
        "(z.B. 'Frage', 'Anweisung', 'Smalltalk' oder andere passende Bezeichnungen)."
    ),
)