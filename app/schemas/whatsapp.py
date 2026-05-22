from pydantic import BaseModel
from typing import Any


class WhatsAppMessageKey(BaseModel):
    remoteJid: str
    fromMe: bool
    id: str


class WhatsAppMessageData(BaseModel):
    key: WhatsAppMessageKey
    pushName: str | None = None
    message: dict[str, Any] | None = None
    messageType: str | None = None
    messageTimestamp: int | None = None
    instanceId: str | None = None


class WhatsAppWebhookPayload(BaseModel):
    event: str
    instance: str
    data: WhatsAppMessageData
    sender: str | None = None

    def get_text(self) -> str | None:
        """Extrai o texto da mensagem independente do tipo."""
        if not self.data.message:
            return None
        msg = self.data.message
        return (
            msg.get("conversation")
            or msg.get("extendedTextMessage", {}).get("text")
            or msg.get("imageMessage", {}).get("caption")
            or None
        )

    def get_phone(self) -> str:
        """Retorna apenas os dígitos do número do remetente."""
        jid = self.data.key.remoteJid
        return jid.split("@")[0]
