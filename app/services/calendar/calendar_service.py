import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.core.config import settings

SCOPES = ["https://www.googleapis.com/auth/calendar"]
TIMEZONE = "America/Sao_Paulo"


def _get_service():
    """Autentica e retorna o serviço do Google Calendar."""
    creds = None
    token_path = settings.google_token_path
    credentials_path = settings.google_credentials_path

    if Path(token_path).exists():
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not Path(credentials_path).exists():
                raise FileNotFoundError(
                    f"credentials.json não encontrado em '{credentials_path}'. "
                    "Baixe no Google Cloud Console e coloque na raiz do projeto."
                )
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)

        with open(token_path, "w") as token:
            token.write(creds.to_json())

    return build("calendar", "v3", credentials=creds)


def listar_proximos_eventos(max_resultados: int = 10) -> list[dict]:
    """Retorna os próximos eventos da agenda."""
    try:
        service = _get_service()
        now = datetime.datetime.now(ZoneInfo(TIMEZONE)).isoformat()
        result = (
            service.events()
            .list(
                calendarId="primary",
                timeMin=now,
                maxResults=max_resultados,
                singleEvents=True,
                orderBy="startTime",
            )
            .execute()
        )
        eventos = result.get("items", [])
        return [
            {
                "id": e.get("id"),
                "titulo": e.get("summary", "Sem título"),
                "inicio": e["start"].get("dateTime", e["start"].get("date")),
                "fim": e["end"].get("dateTime", e["end"].get("date")),
                "local": e.get("location"),
                "descricao": e.get("description"),
            }
            for e in eventos
        ]
    except HttpError as e:
        raise RuntimeError(f"Erro Google Calendar ao listar: {e}") from e


def criar_evento(
    titulo: str,
    data_inicio: str,
    data_fim: str,
    descricao: str = "",
    local: str = "",
    convidados: list[str] | None = None,
) -> dict:
    """
    Cria um evento na agenda.
    data_inicio e data_fim no formato ISO 8601: 'YYYY-MM-DDTHH:MM:SS'
    """
    try:
        service = _get_service()
        body: dict = {
            "summary": titulo,
            "description": descricao,
            "location": local,
            "start": {"dateTime": data_inicio, "timeZone": TIMEZONE},
            "end": {"dateTime": data_fim, "timeZone": TIMEZONE},
        }
        if convidados:
            body["attendees"] = [{"email": e} for e in convidados]

        evento = service.events().insert(calendarId="primary", body=body).execute()
        return {
            "id": evento.get("id"),
            "titulo": evento.get("summary"),
            "link": evento.get("htmlLink"),
            "inicio": evento["start"].get("dateTime"),
            "fim": evento["end"].get("dateTime"),
        }
    except HttpError as e:
        raise RuntimeError(f"Erro Google Calendar ao criar evento: {e}") from e


def _to_rfc3339(dt_str: str) -> str:
    """Garante que a string datetime tenha offset de fuso horário (RFC 3339)."""
    if dt_str.endswith("Z") or "+" in dt_str:
        return dt_str
    # Offset negativo: 'YYYY-MM-DDTHH:MM:SS-HH:MM'
    parts = dt_str.split("T")
    if len(parts) == 2 and "-" in parts[1]:
        return dt_str
    return dt_str + "-03:00"


def verificar_disponibilidade(data_inicio: str, data_fim: str) -> bool:
    """
    Verifica se há conflito de eventos no intervalo informado.
    Retorna True se estiver livre, False se houver conflito.
    data_inicio e data_fim no formato 'YYYY-MM-DDTHH:MM:SS' (sem fuso) ou ISO 8601 completo.
    """
    try:
        service = _get_service()
        result = (
            service.freebusy()
            .query(
                body={
                    "timeMin": _to_rfc3339(data_inicio),
                    "timeMax": _to_rfc3339(data_fim),
                    "timeZone": TIMEZONE,
                    "items": [{"id": "primary"}],
                }
            )
            .execute()
        )
        busy = result.get("calendars", {}).get("primary", {}).get("busy", [])
        return len(busy) == 0
    except HttpError as e:
        raise RuntimeError(f"Erro Google Calendar ao verificar disponibilidade: {e}") from e
