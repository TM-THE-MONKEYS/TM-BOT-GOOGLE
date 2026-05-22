"""
Chat interativo no terminal — usa o mesmo agente do bot WhatsApp.
Permite testar o fluxo completo (Gemini + Google Calendar) sem WhatsApp.
"""
import os
import sys
from pathlib import Path

# Garante que o pacote app/ seja encontrado
sys.path.insert(0, str(Path(__file__).resolve().parent))

from dotenv import load_dotenv

base_dir = Path(__file__).resolve().parent
for p in [base_dir / ".env", base_dir / ".venv" / ".env"]:
    if p.exists():
        load_dotenv(dotenv_path=str(p))
        break

# Compatibilidade com chave legada GEMINAI_API_KEY
if not os.getenv("GEMINI_API_KEY") and os.getenv("GEMINAI_API_KEY"):
    os.environ["GEMINI_API_KEY"] = os.environ["GEMINAI_API_KEY"]

from app.core.config import settings

# Mantém exportações que os testes antigos esperam
API_KEY = settings.gemini_api_key
MODEL_NAME = settings.gemini_model

try:
    from google import genai
    client = genai.Client(api_key=API_KEY) if API_KEY else None
    chat_session = client.chats.create(model=MODEL_NAME) if client else None
except Exception:
    client = None
    chat_session = None


def chat():
    """Chat simples via console usando o agente completo."""
    print("\n" + "=" * 60)
    print("BOT DE AGENDAMENTOS — MODO TERMINAL")
    print("=" * 60)
    print("Comandos: 'sair' para encerrar | '/reset' para nova conversa\n")

    phone = "terminal_user"

    # Tenta usar o agente completo (Gemini + Calendar tools)
    try:
        from app.services.ai.agent import processar_mensagem, limpar_historico
        use_agent = bool(settings.gemini_api_key)
    except ImportError:
        use_agent = False
        processar_mensagem = None
        limpar_historico = None

    while True:
        try:
            user_input = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAté logo!")
            break

        if not user_input:
            continue

        if user_input.lower() in ["sair", "exit", "quit"]:
            print("Até logo!")
            break

        if user_input.lower() in ["/reset", "/limpar"]:
            if limpar_historico:
                limpar_historico(phone)
            print("Bot: Conversa reiniciada!\n")
            continue

        print("Bot: ", end="", flush=True)

        if use_agent and processar_mensagem:
            try:
                resposta = processar_mensagem(phone, user_input)
                print(resposta)
            except Exception as e:
                print(f"[Erro no agente: {e}]")
        elif chat_session:
            try:
                response = chat_session.send_message(user_input)
                print(getattr(response, "text", None) or response)
            except Exception as e:
                print(f"[Erro: {e}]")
        else:
            print(f"Simulated response to: {user_input}")

        print()


if __name__ == "__main__":
    chat()
