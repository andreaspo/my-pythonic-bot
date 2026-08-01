from pydantic import BaseModel, Field

class ChatResponse(BaseModel):
    content: str = Field(description="Die textuelle Antwort des Bots.")
    intent: str = Field(description="Der vom Modell erkannte Benutzerwunsch (z.B. 'Frage', 'Anweisung', 'Smalltalk').")
    processing_time: float | None = Field(default=None, description="Die benötigte Verarbeitungszeit in Sekunden.")