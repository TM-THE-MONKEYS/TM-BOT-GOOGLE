"""
Cliente para a Evolution API — envia mensagens de volta ao WhatsApp.
"""
import httpx

from app.core.config import settings


def _headers() -> dict:
    return {
        "apikey": settings.evolution_api_key,
        "Content-Type": "application/json",
    }


def _base_url() -> str:
    return settings.evolution_api_url.rstrip("/")


def enviar_mensagem(phone: str, texto: str) -> bool:
    """
    Envia uma mensagem de texto para um número via Evolution API.

    Args:
        phone: Número no formato internacional sem '+' (ex: '5511999999999').
        texto: Texto a ser enviado.

    Returns:
        True se enviado com sucesso, False caso contrário.
    """
    url = f"{_base_url()}/message/sendText/{settings.evolution_instance}"
    payload = {
        "number": phone,
        "text": texto,
        "delay": 1200,
        "quoted": None,
        "linkPreview": False,
        "mentionsEveryOne": False,
    }
    try:
        response = httpx.post(url, json=payload, headers=_headers(), timeout=15)
        response.raise_for_status()
        return True
    except httpx.HTTPError as e:
        print(f"[WhatsApp] Erro ao enviar mensagem para {phone}: {e}")
        return False


def enviar_reacao(phone: str, message_id: str, emoji: str = "✅") -> bool:
    """Envia uma reação a uma mensagem específica."""
    url = f"{_base_url()}/message/sendReaction/{settings.evolution_instance}"
    payload = {
        "key": {"remoteJid": f"{phone}@s.whatsapp.net", "id": message_id},
        "reaction": emoji,
    }
    try:
        response = httpx.post(url, json=payload, headers=_headers(), timeout=10)
        response.raise_for_status()
        return True
    except httpx.HTTPError as e:
        print(f"[WhatsApp] Erro ao enviar reação: {e}")
        return False
