import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dotenv import load_dotenv
for p in [Path(".env"), Path(".venv/.env")]:
    if p.exists():
        load_dotenv(dotenv_path=str(p))
        break

if not os.getenv("GEMINI_API_KEY"):
    os.environ["GEMINI_API_KEY"] = os.getenv("GEMINAI_API_KEY", "")
os.environ.setdefault("EVOLUTION_API_KEY", "test")

from app.services.calendar.calendar_service import (
    listar_proximos_eventos,
    verificar_disponibilidade,
)

print("=" * 50)
print("TESTE GOOGLE CALENDAR")
print("=" * 50)

print("\n[1] Autenticando e listando eventos...")
try:
    eventos = listar_proximos_eventos(5)
    if eventos:
        print(f"Encontrados {len(eventos)} eventos futuros:")
        for e in eventos:
            print(f"  - {e['titulo']} | {e['inicio']}")
    else:
        print("Nenhum evento futuro na agenda.")
    print("OK!")
except FileNotFoundError as err:
    print(f"ERRO: {err}")
    sys.exit(1)
except Exception as err:
    print(f"ERRO inesperado: {err}")
    sys.exit(1)

print("\n[2] Verificando disponibilidade de horario...")
try:
    livre = verificar_disponibilidade(
        "2026-05-30T10:00:00-03:00",
        "2026-05-30T11:00:00-03:00",
    )
    status = "LIVRE" if livre else "OCUPADO"
    print(f"30/05 das 10h-11h: {status}")
    print("OK!")
except Exception as err:
    print(f"ERRO: {err}")

print("\n[RESULTADO] Google Calendar integrado com sucesso!")
