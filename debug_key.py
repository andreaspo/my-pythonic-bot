import os
import sys
from dotenv import load_dotenv

# 1. Umgebungsvariablen laden
load_dotenv()

gemini_key = os.getenv("GEMINI_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

print("=== Gemini API-Key Diagnosetool ===")
if not gemini_key and not google_key:
    print("❌ FEHLER: Weder GEMINI_API_KEY noch GOOGLE_API_KEY wurde in der .env-Datei gefunden!")
    print("Bitte erstelle eine .env Datei im aktuellen Ordner mit:")
    print("GEMINI_API_KEY=dein_api_key")
    sys.exit(1)

active_key = gemini_key or google_key
key_source = "GEMINI_API_KEY" if gemini_key else "GOOGLE_API_KEY"

# Maskierung für sichere Anzeige
if len(active_key) > 10:
    masked_key = f"{active_key[:6]}...{active_key[-4:]}"
else:
    masked_key = "Zu kurz (Ungültig)"

print(f"Gefundener Schlüssel: {key_source}")
print(f"Länge des Schlüssels: {len(active_key)} Zeichen")
print(f"Maskierte Vorschau:  {masked_key}")

if active_key.strip() != active_key:
    print("⚠️ WARNUNG: Der API-Key enthält führende oder folgende Leerzeichen/Whitespace! Bitte in der .env bereinigen.")

# 2. Verbindungstest über google-generativeai
print("\n1. Teste direkte Verbindung über 'google-generativeai'...")
try:
    import google.generativeai as genai
    genai.configure(api_key=active_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Antworte mit dem Wort 'OK'.")
    print("✅ ERFOLG: Verbindung über google-generativeai war erfolgreich!")
    print(f"   Antwort vom Modell: '{response.text.strip()}'")
except Exception as e:
    print(f"❌ FEHLER bei google-generativeai: {e}")

# 3. Verbindungstest über REST API (HTTP)
print("\n2. Teste direkte HTTP-Anfrage an die Google API...")
try:
    import requests
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={active_key}"
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": "Hi"}]}]}
    
    res = requests.post(url, json=payload, headers=headers)
    if res.status_code == 200:
        print("✅ ERFOLG: HTTP REST API Anfrage war erfolgreich!")
    else:
        print(f"❌ FEHLER: HTTP Status {res.status_code}")
        print(f"   Antwort: {res.text}")
except ImportError:
    print("ℹ️ 'requests' ist nicht installiert. Installiere es mit 'uv add requests', um diesen Test durchzuführen.")
except Exception as e:
    print(f"❌ FEHLER bei HTTP REST API: {e}")
