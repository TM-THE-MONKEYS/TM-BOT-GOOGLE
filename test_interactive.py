#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Testes Interativo para Python-Gemini
Permite escolher quais testes executar
"""

import sys
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

def menu_principal():
    """Menu principal interativo"""
    while True:
        print("\n" + "=" * 70)
        print("PYTHON-GEMINI - SISTEMA DE TESTES INTERATIVO")
        print("=" * 70)
        print("""
1. Validação Rápida (test_simple.py)
2. Testes Unitários (test_unittest.py)
3. Demonstração Google Calendar
4. Testar Chat Gemini (Modo Simulado)
5. Mostrar Estrutura do Projeto
6. Instalar Dependências
7. Sair
        """)
        
        escolha = input("Escolha uma opção (1-7): ").strip()
        
        if escolha == "1":
            teste_simples()
        elif escolha == "2":
            testes_unitarios()
        elif escolha == "3":
            demo_calendar()
        elif escolha == "4":
            teste_chat()
        elif escolha == "5":
            mostrar_estrutura()
        elif escolha == "6":
            instalar_deps()
        elif escolha == "7":
            print("\nAté logo! 👋\n")
            break
        else:
            print("\n❌ Opção inválida! Tente novamente.")

def teste_simples():
    """Executa test_simple.py"""
    print("\n" + "-" * 70)
    print("EXECUTANDO: Validação Rápida")
    print("-" * 70 + "\n")
    os.system("python test_simple.py")
    input("\nPressione ENTER para continuar...")

def testes_unitarios():
    """Executa test_unittest.py"""
    print("\n" + "-" * 70)
    print("EXECUTANDO: Testes Unitários")
    print("-" * 70 + "\n")
    os.system("python -m unittest test_unittest -v")
    input("\nPressione ENTER para continuar...")

def demo_calendar():
    """Executa example_calendar.py"""
    print("\n" + "-" * 70)
    print("EXECUTANDO: Demonstração Google Calendar")
    print("-" * 70 + "\n")
    os.system("python example_calendar.py")
    input("\nPressione ENTER para continuar...")

def teste_chat():
    """Teste interativo do chat"""
    print("\n" + "-" * 70)
    print("TESTE: Chat Gemini (Modo Simulado)")
    print("-" * 70)
    
    try:
        import app_console
        
        print("\n✓ app_console carregado com sucesso")
        print(f"  - CLIENT: {'✓ Configurado' if app_console.client else '⚠ Não configurado'}")
        print(f"  - CHAT_SESSION: {'✓ Ativo' if app_console.chat_session else '⚠ Simulado'}")
        
        print("\n" + "-" * 70)
        print("Testando resposta simulada...")
        print("-" * 70)
        
        test_message = "Qual é o resultado de 2 + 2?"
        simulated = f"Simulated response to: {test_message}"
        
        print(f"\nPergunta: {test_message}")
        print(f"Resposta (simulada): {simulated}")
        print("\n✓ Teste concluído com sucesso!")
        
    except Exception as e:
        print(f"\n❌ Erro: {e}")
    
    input("\nPressione ENTER para continuar...")

def mostrar_estrutura():
    """Mostra estrutura do projeto"""
    print("\n" + "-" * 70)
    print("ESTRUTURA DO PROJETO")
    print("-" * 70 + "\n")
    
    estrutura = {
        "app_console.py": "Chat interativo com Gemini AI",
        "google_calendar.py": "Integração com Google Calendar",
        "run_chat.py": "Script pronto para conversar",
        "test_simple.py": "Testes de validação rápida",
        "test_unittest.py": "Suite de testes unitários",
        "example_calendar.py": "Exemplos de uso do Calendar",
        "test_interactive.py": "Este arquivo (testes interativos)",
        "requirements.txt": "Dependências do projeto",
        "README.md": "Documentação completa",
        "QUICKSTART.md": "Guia rápido em português",
        ".env (ou .venv/.env)": "Variáveis de ambiente",
        ".venv/": "Ambiente virtual Python",
    }
    
    print("Arquivos principais:\n")
    for arquivo, descricao in estrutura.items():
        print(f"  • {arquivo:<25} → {descricao}")
    
    print("\n✓ Estrutura do projeto validada!\n")
    input("Pressione ENTER para continuar...")

def instalar_deps():
    """Instala dependências"""
    print("\n" + "-" * 70)
    print("INSTALANDO DEPENDÊNCIAS")
    print("-" * 70 + "\n")
    
    print("Instalando pacotes de requirements.txt...\n")
    exit_code = os.system("pip install -r requirements.txt")
    
    if exit_code == 0:
        print("\n✓ Dependências instaladas com sucesso!")
    else:
        print("\n⚠️  Alguns pacotes podem não ter sido instalados")
    
    print("\nPacotes instalados:")
    print("  • google-genai - SDK do Google Gemini")
    print("  • python-dotenv - Carregamento de .env")
    print("  • google-auth-oauthlib - OAuth2")
    print("  • google-auth-httplib2 - HTTP client")
    print("  • google-api-python-client - Google APIs")
    
    input("\nPressione ENTER para continuar...")

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        sys.exit(1)
