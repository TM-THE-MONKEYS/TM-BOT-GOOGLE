#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Teste e Demonstração das Integrações
Permite escolher qual integração testar
"""

import sys
import os
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

def menu_principal():
    """Menu principal das integrações"""
    
    while True:
        print("\n" + "=" * 70)
        print("INTEGRAÇÕES GEMINI + GOOGLE CALENDAR")
        print("=" * 70)
        print("""
1. 🟢 INTEGRAÇÃO BÁSICA
   └─ Gemini com reconhecimento simples de comandos
   └─ Semi-automática, requer confirmações
   
2. 🔵 INTEGRAÇÃO AVANÇADA (Function Calling)
   └─ Gemini com IA completa (tipo ChatGPT)
   └─ Automática, super inteligente
   
3. 📖 Comparar as duas
4. ℹ️  Ver documentação
5. 🧪 Testar conexão com Google Calendar
6. Sair
        """)
        
        escolha = input("Escolha uma opção (1-6): ").strip()
        
        if escolha == "1":
            executar_integracao_basica()
        elif escolha == "2":
            executar_integracao_avancada()
        elif escolha == "3":
            comparar_integracao()
        elif escolha == "4":
            mostrar_documentacao()
        elif escolha == "5":
            testar_conexao()
        elif escolha == "6":
            print("\n👋 Até logo!\n")
            break
        else:
            print("\n❌ Opção inválida!")

def executar_integracao_basica():
    """Executa a integração básica"""
    
    print("\n" + "=" * 70)
    print("INICIANDO INTEGRAÇÃO BÁSICA")
    print("=" * 70)
    print("""
Características:
  ✅ Reconhecimento de palavras-chave simples
  ✅ Criação de eventos passo a passo
  ✅ Listagem de eventos
  ✅ Análise de disponibilidade
  
Exemplos de comandos:
  • "Listar meus eventos"
  • "Cria um evento"
  • "Quando estou disponível?"
  
💡 Digite 'sair' para voltar ao menu
    """)
    
    input("Pressione ENTER para começar...")
    
    try:
        subprocess.run([sys.executable, str(PROJECT_ROOT / "integrated_chat.py")])
    except KeyboardInterrupt:
        print("\n[Voltando ao menu...]")
    except Exception as e:
        print(f"\n❌ Erro: {e}")

def executar_integracao_avancada():
    """Executa a integração avançada"""
    
    print("\n" + "=" * 70)
    print("INICIANDO INTEGRAÇÃO AVANÇADA (Function Calling)")
    print("=" * 70)
    print("""
Características:
  ✅ IA completa entende qualquer comando
  ✅ Executa automaticamente sem confirmação
  ✅ Similar a ChatGPT com plugins
  ✅ Muito mais inteligente
  
Exemplos de comandos:
  • "Crie uma reunião chamada 'Review' amanhã às 14h"
  • "Meus próximos 3 compromissos"
  • "Quando eu estou livre amanhã?"
  • "Marque um café para próxima terça"
  
💡 Digite 'sair' para voltar ao menu
    """)
    
    input("Pressione ENTER para começar...")
    
    try:
        subprocess.run([sys.executable, str(PROJECT_ROOT / "advanced_integrated_chat.py")])
    except KeyboardInterrupt:
        print("\n[Voltando ao menu...]")
    except Exception as e:
        print(f"\n❌ Erro: {e}")

def comparar_integracao():
    """Mostra comparação detalhada"""
    
    print("\n" + "=" * 70)
    print("COMPARAÇÃO: BÁSICA vs AVANÇADA")
    print("=" * 70)
    print("""
┌─────────────────────────────────────────────────────────────────────┐
│                    INTEGRAÇÃO BÁSICA                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│ 📋 Reconhecimento:                                                  │
│    • Busca por palavras-chave (regex)                              │
│    • Exatidão: ~70%                                                │
│                                                                     │
│ 🤖 Inteligência:                                                   │
│    • Gemini responde perguntas genéricas                           │
│    • Comandos calendário via regex                                 │
│                                                                     │
│ ⚙️  Automação:                                                     │
│    • Semi-automática                                               │
│    • Requer confirmação do usuário                                 │
│    • Guia interativa passo a passo                                 │
│                                                                     │
│ 💰 Custo:                                                          │
│    • Menos chamadas de API                                         │
│    • Mais barato                                                   │
│                                                                     │
│ ⚡ Velocidade:                                                     │
│    • Resposta rápida                                               │
│    • Sem chamadas extras                                           │
│                                                                     │
│ 🎓 Uso:                                                            │
│    • Ideal para iniciantes                                         │
│    • Hobby/teste                                                   │
│    • Aprendizado                                                   │
│                                                                     │
│ Comando: python integrated_chat.py                                 │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│               INTEGRAÇÃO AVANÇADA (Function Calling)               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│ 📋 Reconhecimento:                                                  │
│    • IA entende linguagem natural                                  │
│    • Exatidão: ~95%+                                               │
│                                                                     │
│ 🤖 Inteligência:                                                   │
│    • Gemini analisa e decide usar ferramentas                      │
│    • Muito mais contexto e compreensão                             │
│    • Similar a ChatGPT com plugins                                 │
│                                                                     │
│ ⚙️  Automação:                                                     │
│    • Totalmente automática                                         │
│    • Executa sem confirmação                                       │
│    • Menos interações do usuário                                   │
│                                                                     │
│ 💰 Custo:                                                          │
│    • Mais chamadas de API                                          │
│    • Custo levemente maior                                         │
│                                                                     │
│ ⚡ Velocidade:                                                     │
│    • Pode ser mais lenta (mais processamento)                      │
│    • Mas automática                                                │
│                                                                     │
│ 🎓 Uso:                                                            │
│    • Ideal para produção                                           │
│    • Automação completa                                            │
│    • Melhor experiência do usuário                                 │
│                                                                     │
│ Comando: python advanced_integrated_chat.py                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘

📊 TABELA RESUMIDA:

Aspecto              │ Básica      │ Avançada
─────────────────────┼─────────────┼──────────────
Entendimento         │ 70%         │ 95%+
Automação            │ Semi        │ Total
Custo                │ $$          │ $$$
Velocidade           │ Rápida      │ Normal
Interações usuário   │ Muitas      │ Poucas
Para Produção        │ ⚠️ Talvez   │ ✅ Sim
Para Aprendizado     │ ✅ Sim      │ ✅ Sim
Recomendado          │ Iniciantes  │ Profissional

    """)
    
    input("\nPressione ENTER para voltar ao menu...")

def mostrar_documentacao():
    """Mostra documentação das integrações"""
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║           DOCUMENTAÇÃO DAS INTEGRAÇÕES                            ║
╚════════════════════════════════════════════════════════════════════╝

📖 Arquivos de Documentação:

1. INTEGRACAO.md
   └─ Guia completo das duas integrações
   └─ Exemplos de uso
   └─ Como estender com novas ferramentas
   
2. README.md
   └─ Visão geral do projeto
   └─ Estrutura de arquivos
   
3. QUICKSTART.md
   └─ Guia rápido em português
   
4. GOOGLE_CALENDAR_SETUP.md
   └─ Como configurar Google Calendar

📚 Ferramentas Disponíveis (Integração Avançada):

1. listar_eventos
   • Lista próximos eventos
   • Parâmetro: quantidade (padrão: 5)
   
2. criar_evento
   • Cria novo evento
   • Parâmetros: título, data_início, data_fim, descrição, local, convidados
   
3. analisar_disponibilidade
   • Analisa horários livres
   • Parâmetro: data (opcional)

🔗 Links Úteis:

• Google Cloud Console: https://console.cloud.google.com/
• Google Calendar: https://calendar.google.com/
• Documentação Gemini: https://ai.google.dev/
• Google Calendar API: https://developers.google.com/calendar

💡 Dicas:

1. Comece com a Integração Básica para entender
2. Depois teste a Integração Avançada
3. Compare as respostas
4. Escolha a melhor para seu caso de uso
5. Estenda com novas ferramentas conforme necessário

🎓 Como Estender:

Adicione novas funções em:
1. _definir_ferramentas() - Defina a função
2. executar_funcao() - Implemente a lógica
3. Pronto! Gemini poderá usar automaticamente

    """)
    
    input("\nPressione ENTER para voltar ao menu...")

def testar_conexao():
    """Testa a conexão com Google Calendar"""
    
    print("\n" + "=" * 70)
    print("TESTANDO CONEXÃO COM GOOGLE CALENDAR")
    print("=" * 70 + "\n")
    
    try:
        subprocess.run([sys.executable, str(PROJECT_ROOT / "test_google_calendar.py")])
    except Exception as e:
        print(f"\n❌ Erro: {e}")

def main():
    """Função principal"""
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║     🤖 INTEGRAÇÕES GEMINI + GOOGLE CALENDAR 📅                   ║
║                                                                    ║
║  Seu assistente de IA agora controla seu calendário!             ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
    """)
    
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)

if __name__ == "__main__":
    main()
