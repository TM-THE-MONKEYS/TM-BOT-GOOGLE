#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste Rápido: Verificar se o Google Calendar funciona
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

print("\n" + "=" * 70)
print("TESTE DE DEPENDÊNCIAS")
print("=" * 70 + "\n")

# Teste 1: google-auth-oauthlib
print("1️⃣  Testando google-auth-oauthlib...")
try:
    from google.oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    print("   ✅ google-auth-oauthlib OK\n")
except ImportError as e:
    print(f"   ❌ Erro: {e}\n")
    sys.exit(1)

# Teste 2: google-api-python-client
print("2️⃣  Testando google-api-python-client...")
try:
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    print("   ✅ google-api-python-client OK\n")
except ImportError as e:
    print(f"   ❌ Erro: {e}\n")
    sys.exit(1)

# Teste 3: Importar GoogleCalendarIntegration
print("3️⃣  Testando GoogleCalendarIntegration...")
try:
    from google_calendar import GoogleCalendarIntegration
    print("   ✅ GoogleCalendarIntegration importada OK\n")
except ImportError as e:
    print(f"   ❌ Erro: {e}\n")
    sys.exit(1)

# Teste 4: Verificar arquivo credentials.json
print("4️⃣  Verificando configuração...")
credentials_path = PROJECT_ROOT / "credentials.json"
if credentials_path.exists():
    print(f"   ✅ credentials.json encontrado\n")
else:
    print(f"   ⚠️  credentials.json NÃO encontrado")
    print(f"      Coloque em: {credentials_path}\n")

print("=" * 70)
print("✅ TODAS AS DEPENDÊNCIAS FUNCIONANDO!")
print("=" * 70)
print("""
🎉 Você pode agora:

1. Executar: python test_google_calendar.py
   └─ Para testar a conexão com Google Calendar

2. Executar: python test_integracao.py
   └─ Para usar as integrações Gemini + Calendar

3. Executar: python advanced_integrated_chat.py
   └─ Para usar a versão avançada com Function Calling

👉 PRÓXIMO PASSO:
   python test_google_calendar.py
""")
