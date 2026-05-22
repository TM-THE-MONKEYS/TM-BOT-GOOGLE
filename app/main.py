from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.webhook import router as webhook_router
from app.core.config import settings

app = FastAPI(
    title="Bot WhatsApp + Agenda",
    description="Agente de IA para agendamentos via WhatsApp com Google Calendar",
    version="1.0.0",
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

app.include_router(webhook_router)


@app.get("/")
async def root():
    return {
        "bot": settings.evolution_instance,
        "status": "running",
        "endpoints": {
            "webhook": "/webhook/whatsapp",
            "health": "/webhook/health",
        },
    }
