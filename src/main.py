from fastapi import FastAPI
from src.schemas import TicketRequest

app = FastAPI(title="AI Eng Skills Lab")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/tickets")
def create_ticket(ticket: TicketRequest):
    return {
        "received": True,
        "ticket": ticket.model_dump(),
    }