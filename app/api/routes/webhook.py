"""
Endpoint que recebe os webhooks da Evolution API (mensagens WhatsApp).
"""
from fastapi import APIRouter, BackgroundTasks, HTTPException, Request
from pydantic import ValidationError

from app.schemas.whatsapp import WhatsAppWebhookPayload
from app.services.ai import agent as ai_agent
from app.services.whatsapp import client as whatsapp_client
from app.core.config import settings

router = APIRouter(prefix="/webhook", tags=["webhook"])


def _processar_e_responder(phone: str, texto: str, message_id: str) -> None:
    """Tarefa em background: chama a IA e envia resposta via WhatsApp."""
    print(f"[Webhook] Processando mensagem de {phone}: {texto[:60]}...")
    try:
        resposta = ai_agent.processar_mensagem(phone, texto)
        whatsapp_client.enviar_mensagem(phone, resposta)
        print(f"[Webhook] Resposta enviada para {phone}")
    except Exception as e:
        print(f"[Webhook] Erro ao processar mensagem de {phone}: {e}")
        whatsapp_client.enviar_mensagem(
            phone,
            "Desculpe, tive um problema ao processar sua mensagem. Tente novamente em instantes.",
        )


@router.post("/whatsapp")
async def receber_mensagem(request: Request, background_tasks: BackgroundTasks):
    """
    Recebe eventos da Evolution API.
    Responde imediatamente 200 OK e processa a IA em background.
    """
    # Valida secret header se configurado
    if settings.webhook_secret:
        auth = request.headers.get("Authorization", "")
        if auth != f"Bearer {settings.webhook_secret}":
            raise HTTPException(status_code=401, detail="Unauthorized")

    body = await request.json()

    # Ignora eventos que não sejam de mensagens recebidas
    event = body.get("event", "")
    if event != "messages.upsert":
        return {"status": "ignored", "event": event}

    try:
        payload = WhatsAppWebhookPayload(**body)
    except (ValidationError, Exception) as e:
        print(f"[Webhook] Payload inválido: {e}")
        return {"status": "invalid_payload"}

    # Ignora mensagens enviadas pelo próprio bot
    if payload.data.key.fromMe:
        return {"status": "ignored", "reason": "own_message"}

    texto = payload.get_text()
    if not texto or not texto.strip():
        return {"status": "ignored", "reason": "no_text"}

    phone = payload.get_phone()

    # Comando para limpar histórico
    if texto.strip().lower() in ["/reset", "/limpar", "/novo"]:
        ai_agent.limpar_historico(phone)
        whatsapp_client.enviar_mensagem(phone, "Conversa reiniciada! Como posso ajudar?")
        return {"status": "ok", "action": "reset"}

    # Processa em background para responder rápido ao webhook
    background_tasks.add_task(
        _processar_e_responder,
        phone=phone,
        texto=texto.strip(),
        message_id=payload.data.key.id,
    )

    return {"status": "ok", "phone": phone}


@router.get("/health")
async def health():
    """Verifica se o webhook está online."""
    return {"status": "online", "bot": settings.evolution_instance}
