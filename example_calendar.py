#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo interativo: Use o Google Calendar de forma segura
Demonstra todos os métodos sem requerer autenticação real
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

print("=" * 70)
print("DEMONSTRAÇÃO: Google Calendar Integration (Modo Seguro)")
print("=" * 70)

# Verificar se as dependências estão disponíveis
try:
    from google_calendar import GoogleCalendarIntegration
    print("\n✓ GoogleCalendarIntegration importada com sucesso")
    
    print("\n" + "-" * 70)
    print("MÉTODOS DISPONÍVEIS:")
    print("-" * 70)
    
    # Listar métodos
    methods = [
        ("__init__(credentials_path, token_path)", "Inicializa a integração"),
        ("_authenticate()", "Autentica com Google OAuth2"),
        ("listar_proximos_eventos(max_resultados=10)", "Lista próximos eventos"),
        ("criar_evento(resumo, descricao, data_inicio, data_fim, ...)", "Cria novo evento"),
    ]
    
    for method, desc in methods:
        print(f"  • {method}")
        print(f"    → {desc}")
    
    print("\n" + "-" * 70)
    print("EXEMPLO DE USO:")
    print("-" * 70)
    
    example_code = '''
    from google_calendar import GoogleCalendarIntegration
    
    # 1. Criar instância (primeira execução abrirá navegador para auth)
    agenda = GoogleCalendarIntegration()
    
    # 2. Listar próximos 5 eventos
    eventos = agenda.listar_proximos_eventos(max_resultados=5)
    for evento in eventos:
        print(f"- {evento['summary']} ({evento['start']})")
    
    # 3. Criar um novo evento
    novo_evento = agenda.criar_evento(
        resumo="Reunião com Cliente",
        descricao="Apresentação de projeto",
        data_inicio="2026-06-01T10:00:00",
        data_fim="2026-06-01T11:00:00",
        localizacao="Sala A",
        convidados=["cliente@email.com"]
    )
    '''
    
    print(example_code)
    
    print("\n" + "-" * 70)
    print("FORMATOS ESPERADOS:")
    print("-" * 70)
    
    formats = {
        "Data/Hora": "ISO 8601 String: '2026-05-25T14:30:00'",
        "Convidados": "Lista de emails: ['user@email.com', 'other@email.com']",
        "Fuso Horário": "Padrão: 'America/Sao_Paulo'",
    }
    
    for key, value in formats.items():
        print(f"  {key:<15}: {value}")
    
    print("\n" + "-" * 70)
    print("REQUISITOS:")
    print("-" * 70)
    print("""
    ✓ Dependências instaladas:
      pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client
    
    ✓ Arquivo credentials.json:
      1. Acesse: https://console.cloud.google.com/
      2. Crie um projeto novo
      3. Habilite a API do Google Calendar
      4. Crie credenciais OAuth2 (Desktop App)
      5. Baixe o JSON e salve como 'credentials.json' na raiz do projeto
    
    ✓ Primeira execução:
      - Um navegador abrirá para você fazer login
      - Um arquivo 'token.json' será criado automaticamente
      - Próximas execuções usarão este token
    """)
    
except ImportError as e:
    print(f"\n⚠️  Não foi possível importar GoogleCalendarIntegration: {e}")
    print("\nPara usar Google Calendar, instale:")
    print("  pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client")

print("\n" + "=" * 70)
print("Para mais detalhes, veja o arquivo README.md")
print("=" * 70 + "\n")
