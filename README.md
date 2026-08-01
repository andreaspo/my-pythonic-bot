# Gemini-Flow-V5 🚀

Gemini-Flow-V5 ist ein typsicherer, asynchroner Chatbot, der auf dem **Pydantic AI** Framework und **Gradio** aufbaut. Als Modell kommt **Gemini 1.5 Flash** zum Einsatz, um extrem schnelle Antwortzeiten zu gewährleisten.

## Features

- **Typsichere Antworten**: Jede Antwort des LLMs wird gegen das Pydantic-Schema (`ChatResponse`) validiert. Das Modell liefert neben der Textantwort (`content`) auch die erkannte Absicht (`intent`) zurück.
- **Asynchrones Streaming**: Echtzeit-Daten-Streaming mit `agent.run_stream()` und `stream_output()` für minimale Latenz (Zero-Latency-UI).
- **Session-Verlauf & Kontext**: Die Gradio-Chat-Historie wird automatisch ausgelesen und in das Format von Pydantic AI (`ModelMessage`) übersetzt. Metadaten-Fußzeilen werden bereinigt, damit der Agent den reinen Verlauf ohne Rauschen sieht.
- **Premium Dark-Theme**: Gradio-Oberfläche mit dem modernen `Soft`-Theme (Farbpalette: Violett/Indigo) und erzwungenem Dark Mode.
- **Performance-Monitoring**: Anzeige der genauen Verarbeitungszeit (`processing_time`) nach Abschluss der Stream-Generierung.

## Projektstruktur

- `models.py`: Definiert das Pydantic-Datenmodell (`ChatResponse`).
- `agent.py`: Konfiguriert den Pydantic AI Agenten mit dem `GoogleProvider` und dem `GoogleModel` für `gemini-1.5-flash`.
- `app.py`: Die Gradio Web-Anwendung mit asynchronem Streaming und Historien-Konvertierung.
- `test_app.py`: Unit-Tests, um die Historien-Konvertierung und das Streaming offline mit dem `TestModel` zu verifizieren.
- `pyproject.toml`:uv-Konfigurationsdatei für das Dependency-Management.

## Installation & Setup

Stelle sicher, dass [uv](https://github.com/astral-sh/uv) auf deinem System installiert ist.

1. **Abhängigkeiten synchronisieren**:
   ```bash
   uv sync
   ```

2. **Umgebungsvariablen konfigurieren**:
   Erstelle eine `.env`-Datei im Projektordner (falls nicht vorhanden) und trage deinen Gemini-API-Key ein:
   ```env
   GEMINI_API_KEY=dein_api_key_hier
   ```
   *(Alternativ wird auch `GOOGLE_API_KEY` unterstützt).*

## Ausführung

Starte die Gradio-Anwendung mit folgendem Befehl:

```bash
uv run python app.py
```

Öffne anschließend die angezeigte Adresse (standardmäßig `http://localhost:7860`) in deinem Browser.

## Tests ausführen

Um die Anwendung offline und ohne API-Kosten/Netzwerkaufrufe zu testen, führe das Testskript aus:

```bash
uv run python test_app.py
```
