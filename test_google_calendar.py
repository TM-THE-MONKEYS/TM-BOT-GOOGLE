#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste de Autenticação do Google Calendar
Script para verificar e testar a conexão com o Google Calendar
"""

import sys
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

def verificar_configuracao():
    """Verifica se tudo está configurado para usar Google Calendar"""
    
    print("\n" + "=" * 70)
    print("TESTE DE CONFIGURAÇÃO: GOOGLE CALENDAR")
    print("=" * 70)
    
    # 1. Verificar credentials.json
    print("\n[1/4] Verificando credentials.json...")
    credentials_path = PROJECT_ROOT / "credentials.json"
    
    if credentials_path.exists():
        print(f"    ✓ Arquivo encontrado: {credentials_path}")
        print(f"    📊 Tamanho: {credentials_path.stat().st_size} bytes")
    else:
        print(f"    ❌ Arquivo NÃO encontrado: {credentials_path}")
        print("\n    📥 Para obter credentials.json:")
        print("       1. Acesse: https://console.cloud.google.com/")
        print("       2. Crie um novo projeto")
        print("       3. Vá em 'Credenciais' → 'Criar Credencial'")
        print("       4. Escolha 'OAuth 2.0 - Desktop App'")
        print("       5. Baixe o arquivo JSON")
        print("       6. Renomeie para 'credentials.json'")
        print(f"       7. Coloque em: {PROJECT_ROOT}")
        return False
    
    # 2. Verificar dependências
    print("\n[2/4] Verificando dependências do Google Calendar...")
    required_packages = [
        "google.auth",
        "google.oauth2",
        "googleapiclient",
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"    ✓ {package}")
        except ImportError:
            print(f"    ❌ {package} - NÃO INSTALADO")
            missing_packages.append(package)
    
    if missing_packages:
        print("\n    📦 Instale com:")
        print("       pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client")
        return False
    
    # 3. Tentar importar módulo
    print("\n[3/4] Importando GoogleCalendarIntegration...")
    try:
        from google_calendar import GoogleCalendarIntegration
        print("    ✓ Módulo importado com sucesso")
    except ImportError as e:
        print(f"    ❌ Erro ao importar: {e}")
        return False
    
    # 4. Testar autenticação
    print("\n[4/4] Testando autenticação (primeira execução abrirá navegador)...")
    try:
        print("    ⏳ Inicializando Google Calendar...")
        agenda = GoogleCalendarIntegration()
        print("    ✓ Autenticação bem-sucedida!")
        print("    📄 Token salvo em: token.json")
        
        return True
        
    except FileNotFoundError as e:
        print(f"    ❌ Erro: {e}")
        print("\n    Certifique-se que credentials.json está na pasta correta")
        return False
    except Exception as e:
        print(f"    ⚠️  Erro durante autenticação: {e}")
        return False

def teste_funcionalidade():
    """Testa a funcionalidade básica"""
    
    print("\n" + "=" * 70)
    print("TESTE DE FUNCIONALIDADE")
    print("=" * 70)
    
    try:
        from google_calendar import GoogleCalendarIntegration
        
        print("\n[1/2] Conectando ao Google Calendar...")
        agenda = GoogleCalendarIntegration()
        print("    ✓ Conectado!")
        
        print("\n[2/2] Listando próximos 3 eventos...")
        eventos = agenda.listar_proximos_eventos(max_resultados=3)
        
        if eventos:
            print(f"    ✓ {len(eventos)} evento(s) encontrado(s):\n")
            for i, evento in enumerate(eventos, 1):
                inicio = evento["start"].get("dateTime", evento["start"].get("date"))
                titulo = evento.get("summary", "Sem título")
                print(f"       {i}. {titulo}")
                print(f"          📅 {inicio}\n")
        else:
            print("    ℹ️  Nenhum evento futuro encontrado")
        
        print("    ✓ Teste concluído com sucesso!")
        return True
        
    except Exception as e:
        print(f"    ❌ Erro: {e}")
        return False

def menu():
    """Menu interativo"""
    
    while True:
        print("\n" + "=" * 70)
        print("TESTE GOOGLE CALENDAR - MENU")
        print("=" * 70)
        print("""
1. Verificar Configuração
2. Testar Autenticação e Listar Eventos
3. Criar um Evento de Teste
4. Ver Instruções de Setup
5. Sair
        """)
        
        escolha = input("Escolha uma opção (1-5): ").strip()
        
        if escolha == "1":
            if verificar_configuracao():
                print("\n✅ Configuração OK!")
            else:
                print("\n⚠️  Configuração incompleta")
        
        elif escolha == "2":
            if teste_funcionalidade():
                print("\n✅ Teste bem-sucedido!")
            else:
                print("\n❌ Teste falhou")
        
        elif escolha == "3":
            criar_evento_teste()
        
        elif escolha == "4":
            mostrar_instrucoes()
        
        elif escolha == "5":
            print("\nAté logo! 👋\n")
            break
        
        else:
            print("\n❌ Opção inválida!")

def criar_evento_teste():
    """Cria um evento de teste"""
    
    print("\n" + "-" * 70)
    print("CRIAR EVENTO DE TESTE")
    print("-" * 70)
    
    try:
        from google_calendar import GoogleCalendarIntegration
        
        print("\nDigite os detalhes do evento:")
        titulo = input("  Título: ").strip() or "Evento de Teste"
        descricao = input("  Descrição: ").strip() or "Evento criado pelo script de teste"
        
        print("\nCriando evento para 3 dias a partir de agora...")
        from datetime import datetime, timedelta
        
        agora = datetime.now()
        data_inicio = agora + timedelta(days=3)
        data_fim = data_inicio + timedelta(hours=1)
        
        agenda = GoogleCalendarIntegration()
        evento = agenda.criar_evento(
            resumo=titulo,
            descricao=descricao,
            data_inicio=data_inicio.isoformat(),
            data_fim=data_fim.isoformat(),
            localizacao="Teste"
        )
        
        if evento:
            print(f"\n✓ Evento criado com sucesso!")
            print(f"  🔗 Link: {evento.get('htmlLink')}")
        else:
            print("\n❌ Erro ao criar evento")
    
    except Exception as e:
        print(f"\n❌ Erro: {e}")

def mostrar_instrucoes():
    """Mostra instruções de setup"""
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║           INSTRUÇÕES DE SETUP - GOOGLE CALENDAR                   ║
╚════════════════════════════════════════════════════════════════════╝

📊 PASSO 1: Acessar Google Cloud Console
   → https://console.cloud.google.com/
   
📊 PASSO 2: Criar um Novo Projeto
   1. Clique em "Selecionar um Projeto"
   2. Clique em "NOVO PROJETO"
   3. Digite o nome (ex: "Python-Gemini")
   4. Clique em "Criar"
   5. Aguarde alguns segundos

📊 PASSO 3: Habilitar Google Calendar API
   → https://console.cloud.google.com/apis/library/calendar-json.googleapis.com
   1. Clique em "Ativar"
   2. Aguarde a ativação

📊 PASSO 4: Criar Credenciais OAuth2
   1. Vá em "Credenciais" (menu esquerdo)
   2. Clique em "+ CRIAR CREDENCIAL"
   3. Escolha "Identificação de usuário final"
   4. Selecione "Aplicação de desktop"
   5. Preencha com:
      - Tipo de app: "Aplicação de desktop"
      - Nome: "Python Gemini Calendar"
   6. Clique em "Criar"

📊 PASSO 5: Baixar credentials.json
   1. Na página de credenciais, clique no download (↓)
   2. Renomeie o arquivo para: credentials.json
   3. Coloque na pasta: c:\\Users\\stefa\\Desktop\\python-gemini\\

📊 PASSO 6: Executar o teste
   python test_google_calendar.py

✅ PRONTO! Na primeira execução, um navegador abrirá para você
   autorizar o acesso ao seu Google Calendar.

🔐 Detalhes de Segurança:
   • credentials.json: Sua chave privada (NUNCA compartilhe)
   • token.json: Token de acesso (criado automaticamente)
   • Ambos devem estar em .gitignore

📚 Links Úteis:
   • Google Cloud Console: https://console.cloud.google.com/
   • Seu Google Calendar: https://calendar.google.com/
   • Documentação Google Calendar API: https://developers.google.com/calendar
    """)

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        sys.exit(1)
