"""
Agente de IA principal: Gemini + LangChain + Ferramentas de Agenda.
Mantém histórico de conversa por número de telefone.
"""
import datetime
from collections import defaultdict

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from app.core.config import settings
from app.agents.calendar_tools import CALENDAR_TOOLS

SYSTEM_PROMPT = f"""Você é um assistente inteligente de agendamentos via WhatsApp.
Hoje é {datetime.date.today().strftime('%d/%m/%Y')}.

Seu papel é:
- Conversar de forma amigável e natural em português
- Entender quando o cliente quer marcar, verificar ou cancelar compromissos
- Usar as ferramentas disponíveis para consultar e gerenciar a agenda
- SEMPRE verificar disponibilidade antes de confirmar um agendamento
- Confirmar todos os dados com o cliente antes de criar o evento
- Responder de forma concisa, adequada para WhatsApp (sem markdown excessivo)

Ferramentas disponíveis:
- listar_agenda: ver próximos compromissos
- verificar_horario_livre: checar se um horário está disponível
- criar_agendamento: criar um novo compromisso na agenda

Fluxo para agendamento:
1. Entender o que o cliente quer marcar
2. Coletar data e horário desejados
3. Verificar disponibilidade com verificar_horario_livre
4. Confirmar dados com o cliente
5. Criar o evento com criar_agendamento
6. Enviar confirmação com todos os detalhes
"""

# Histórico de conversas por número de telefone (em memória)
_conversation_history: dict[str, list] = defaultdict(list)


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model=settings.gemini_model,
        google_api_key=settings.gemini_api_key,
        temperature=0.7,
    )


def processar_mensagem(phone: str, texto: str) -> str:
    """
    Processa uma mensagem do usuário e retorna a resposta do agente.
    Mantém contexto de conversa separado por número de telefone.
    """
    llm = _get_llm()
    agent = create_react_agent(llm, CALENDAR_TOOLS)

    history = _conversation_history[phone]
    history.append(HumanMessage(content=texto))

    messages = [SystemMessage(content=SYSTEM_PROMPT)] + history

    result = agent.invoke({"messages": messages})
    last_message = result["messages"][-1]
    response_text = last_message.content

    history.append(last_message)

    # Limita histórico a 20 mensagens por sessão para não sobrecarregar o contexto
    if len(history) > 20:
        _conversation_history[phone] = history[-20:]

    return response_text


def limpar_historico(phone: str) -> None:
    """Limpa o histórico de conversa de um número."""
    _conversation_history.pop(phone, None)
