"""
Ferramentas LangChain que o agente de IA pode chamar para gerenciar a agenda.
"""
from langchain_core.tools import tool

from app.services.calendar import calendar_service


@tool
def listar_agenda(max_resultados: int = 5) -> str:
    """
    Lista os próximos eventos da agenda do Google Calendar.
    Use quando o usuário quiser saber o que tem marcado, perguntar sobre
    compromissos, ou verificar a agenda.

    Args:
        max_resultados: Quantidade máxima de eventos a retornar (padrão 5).
    """
    try:
        eventos = calendar_service.listar_proximos_eventos(max_resultados)
        if not eventos:
            return "Não há eventos futuros na agenda."
        linhas = ["Próximos eventos na agenda:"]
        for i, e in enumerate(eventos, 1):
            linhas.append(
                f"{i}. {e['titulo']} — {e['inicio']} até {e['fim']}"
                + (f" | Local: {e['local']}" if e.get("local") else "")
            )
        return "\n".join(linhas)
    except Exception as exc:
        return f"Erro ao buscar agenda: {exc}"


@tool
def verificar_horario_livre(data_inicio: str, data_fim: str) -> str:
    """
    Verifica se um horário está disponível na agenda.
    Use antes de criar um evento para checar conflitos.

    Args:
        data_inicio: Data e hora de início no formato 'YYYY-MM-DDTHH:MM:SS'.
        data_fim: Data e hora de fim no formato 'YYYY-MM-DDTHH:MM:SS'.
    """
    try:
        livre = calendar_service.verificar_disponibilidade(data_inicio, data_fim)
        if livre:
            return f"O horário de {data_inicio} até {data_fim} está LIVRE para agendamento."
        return f"O horário de {data_inicio} até {data_fim} está OCUPADO. Sugira outro horário."
    except Exception as exc:
        return f"Erro ao verificar disponibilidade: {exc}"


@tool
def criar_agendamento(
    titulo: str,
    data_inicio: str,
    data_fim: str,
    descricao: str = "",
    local: str = "",
    email_convidado: str = "",
) -> str:
    """
    Cria um novo evento/agendamento no Google Calendar.
    Use quando o usuário confirmar que quer marcar um compromisso.
    SEMPRE verifique disponibilidade antes com verificar_horario_livre.

    Args:
        titulo: Nome do evento (ex: 'Consulta com João').
        data_inicio: Data e hora de início no formato 'YYYY-MM-DDTHH:MM:SS'.
        data_fim: Data e hora de fim no formato 'YYYY-MM-DDTHH:MM:SS'.
        descricao: Descrição opcional do evento.
        local: Local opcional do evento.
        email_convidado: Email do cliente para adicionar como convidado (opcional).
    """
    try:
        convidados = [email_convidado] if email_convidado else None
        evento = calendar_service.criar_evento(
            titulo=titulo,
            data_inicio=data_inicio,
            data_fim=data_fim,
            descricao=descricao,
            local=local,
            convidados=convidados,
        )
        return (
            f"✅ Agendamento criado com sucesso!\n"
            f"📅 {evento['titulo']}\n"
            f"🕐 {evento['inicio']} até {evento['fim']}\n"
            f"🔗 {evento['link']}"
        )
    except Exception as exc:
        return f"Erro ao criar agendamento: {exc}"


CALENDAR_TOOLS = [listar_agenda, verificar_horario_livre, criar_agendamento]
