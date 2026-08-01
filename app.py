import os
import time
import asyncio
import gradio as gr
from agent import agent
from pydantic_ai.messages import ModelRequest, ModelResponse, UserPromptPart, TextPart, ModelMessage

def convert_gradio_history(gradio_history) -> list[ModelMessage]:
    pydantic_history = []
    for msg in gradio_history:
        role = msg.get("role")
        content = msg.get("content")
        if not role or not isinstance(content, str):
            continue
        if role == "user":
            pydantic_history.append(ModelRequest(parts=[UserPromptPart(content=content)]))
        elif role == "assistant":
            # Bereinige die Metadaten, damit das Modell nur die eigentliche Antwort sieht
            cleaned_content = content
            if "\n\n---" in content:
                cleaned_content = content.split("\n\n---")[0]
            pydantic_history.append(ModelResponse(parts=[TextPart(content=cleaned_content)]))
    return pydantic_history

async def chat_interface(message: str, history: list):
    start_time = time.time()
    
    # 1. Konvertiere Gradio-Verlauf in Pydantic AI Nachrichtenverlauf
    pydantic_history = convert_gradio_history(history)
    
    # 2. Führe den asynchronen Stream aus
    async with agent.run_stream(message, message_history=pydantic_history) as result:
        # 3. Streame Teilergebnisse an das UI
        async for partial_res in result.stream_output(debounce_by=0.1):
            content = partial_res.content or ""
            intent = partial_res.intent or "..."
            yield f"{content}\n\n---\n**Intent:** `{intent}`"
            
        # 4. Abschließende Validierung und Zeiterfassung
        elapsed_time = time.time() - start_time
        final_res = await result.get_output()
        final_content = final_res.content or ""
        final_intent = final_res.intent or "..."
        yield f"{final_content}\n\n---\n**Intent:** `{final_intent}`\n**Verarbeitungszeit:** `{elapsed_time:.2f}s`"

# Custom CSS für edlen dunklen Hintergrund
custom_css = """
body {
    background-color: #0b0f19 !important;
}
"""

# Premium Violett/Indigo Design
theme = gr.themes.Soft(
    primary_hue="violet",
    secondary_hue="indigo",
    neutral_hue="slate",
)

with gr.Blocks(title="Gemini-Flow-V5") as demo:
    gr.Markdown(
        """
        # 🚀 Gemini-Flow-V5 Chatbot
        Ein typsicherer, asynchroner Chatbot basierend auf **Pydantic AI** und **Gemini 1.5 Flash**.
        """
    )
    
    chat = gr.ChatInterface(
        fn=chat_interface,
        examples=[
            "Erkläre den Unterschied zwischen einer Frage und einer Anweisung.",
            "Schreibe ein kurzes Python-Skript für Fibonacci-Zahlen.",
            "Erzähl mir einen lustigen Flachwitz!"
        ]
    )
    
    # Erzwinge Dark Mode beim Laden der Seite
    demo.load(None, js="() => { document.documentElement.classList.add('dark'); }")

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0", 
        server_port=7860,
        theme=theme,
        css=custom_css,
    )