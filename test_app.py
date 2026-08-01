import asyncio
import time
from pydantic_ai.models.test import TestModel
from app import chat_interface, convert_gradio_history
from agent import agent
from models import ChatResponse

async def main():
    print("=== Testing History Conversion ===")
    gradio_history = [
        {"role": "user", "content": "Hallo"},
        {"role": "assistant", "content": "Hi there!\n\n---\n**Intent:** `Smalltalk`\n**Verarbeitungszeit:** `0.05s`"},
        {"role": "user", "content": "Wie geht's?"}
    ]
    pyd_history = convert_gradio_history(gradio_history)
    
    assert len(pyd_history) == 2, f"Expected 2 messages, got {len(pyd_history)}"
    assert pyd_history[0].parts[0].content == "Hallo", f"Expected 'Hallo', got {pyd_history[0].parts[0].content}"
    assert pyd_history[1].parts[0].content == "Hi there!", f"Expected 'Hi there!', got {pyd_history[1].parts[0].content}"
    print("History conversion: PASS")

    print("\n=== Testing Chat Interface Streaming with TestModel ===")
    test_model = TestModel()
    
    # Override the production model with TestModel for offline testing
    with agent.override(model=test_model):
        yields = []
        async for chunk in chat_interface("Test message", []):
            yields.append(chunk)
            print(f"Yielded chunk: {repr(chunk)}")
            
        assert len(yields) > 0, "Chat interface did not yield any chunks"
        assert "Verarbeitungszeit:" in yields[-1], "Final chunk should contain processing time info"
        assert "Intent:" in yields[-1], "Final chunk should contain intent info"
        print("Chat interface streaming: PASS")

if __name__ == "__main__":
    asyncio.run(main())
