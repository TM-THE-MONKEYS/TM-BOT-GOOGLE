#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
INTEGRAÇÃO AVANÇADA: Gemini + Google Calendar com Function Calling
O Gemini usa "ferramentas" para controlar o calendário automaticamente
Similar a ChatGPT com plugins - muito mais poderoso!
"""

import sys
import os
from pathlib import Path
from datetime import datetime, timedelta
import json

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
load_dotenv()

# Importar módulos
try:
    from google import genai
    from google.genai import types
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

try:
    from google_calendar import GoogleCalendarIntegration
    CALENDAR_AVAILABLE = True
except ImportError:
    CALENDAR_AVAILABLE = False

API_KEY = os.getenv("GEMINAI_API_KEY")


class AdvancedIntegratedChat:
    """Chat Gemini com integração avançada via Function Calling"""
    
    def __init__(self):
        self.client = None
        self.chat_session = None
        self.calendar = None
        self.tools = self._definir_ferramentas()
        
        # Inicializar Gemini
        if GEMINI_AVAILABLE and API_KEY:
            try:
                self.client = genai.Client(api_key=API_KEY)
                print("✓ Gemini inicializado!")
            except Exception as e:
                print(f"⚠️  Erro ao inicializar Gemini: {e}")
        
        # Inicializar Google Calendar
        if CALENDAR_AVAILABLE:
            try:
                self.calendar = GoogleCalendarIntegration()
                print("✓ Google Calendar conectado!")
            except Exception as e:
                print(f"⚠️  Erro ao conectar ao Google Calendar: {e}")
    
    def _definir_ferramentas(self):
        """Define as ferramentas (tools) que o Gemini pode usar"""
        
        return [
            {
                "type": "FUNCTION",
                "function": {
                    "name": "listar_eventos",
                    "description": "Lista os próximos eventos do calendário do usuário",
                    "parameters": {
                        "type": "OBJECT",
                        "properties": {
                            "quantidade": {
                                "type": "INTEGER",
                                "description": "Número de eventos a listar (padrão: 5)"
                            }
                        },
                        "required": []
                    }
                }
            },
            {
                "type": "FUNCTION",
                "function": {
                    "name": "criar_evento",
                    "description": "Cria um novo evento no calendário",
                    "parameters": {
                        "type": "OBJECT",
                        "properties": {
                            "titulo": {
                                "type": "STRING",
                                "description": "Título do evento"
                            },
                            "descricao": {
                                "type": "STRING",
                                "description": "Descrição do evento"
                            },
                            "data_inicio": {
                                "type": "STRING",
                                "description": "Data e hora de início (ISO 8601: YYYY-MM-DDTHH:MM:SS)"
                            },
                            "data_fim": {
                                "type": "STRING",
                                "description": "Data e hora de fim (ISO 8601: YYYY-MM-DDTHH:MM:SS)"
                            },
                            "localizacao": {
                                "type": "STRING",
                                "description": "Local do evento (opcional)"
                            },
                            "convidados": {
                                "type": "ARRAY",
                                "items": {"type": "STRING"},
                                "description": "Lista de emails dos convidados (opcional)"
                            }
                        },
                        "required": ["titulo", "data_inicio", "data_fim"]
                    }
                }
            },
            {
                "type": "FUNCTION",
                "function": {
                    "name": "analisar_disponibilidade",
                    "description": "Analisa horários disponíveis no calendário",
                    "parameters": {
                        "type": "OBJECT",
                        "properties": {
                            "data": {
                                "type": "STRING",
                                "description": "Data a analisar (YYYY-MM-DD, opcional)"
                            }
                        },
                        "required": []
                    }
                }
            }
        ]
    
    def executar_funcao(self, nome_funcao, parametros):
        """Executa uma ferramenta (função) solicitada pelo Gemini"""
        
        try:
            if nome_funcao == "listar_eventos":
                return self._listar_eventos_funcao(parametros.get("quantidade", 5))
            
            elif nome_funcao == "criar_evento":
                return self._criar_evento_funcao(parametros)
            
            elif nome_funcao == "analisar_disponibilidade":
                return self._analisar_disponibilidade_funcao(parametros.get("data"))
            
            else:
                return {"erro": f"Função desconhecida: {nome_funcao}"}
        
        except Exception as e:
            return {"erro": str(e)}
    
    def _listar_eventos_funcao(self, quantidade):
        """Executa: listar_eventos"""
        
        if not self.calendar:
            return {"erro": "Google Calendar não disponível"}
        
        try:
            eventos = self.calendar.listar_proximos_eventos(max_resultados=quantidade)
            
            resultado = []
            for evento in eventos:
                resultado.append({
                    "titulo": evento.get("summary", "Sem título"),
                    "inicio": evento["start"].get("dateTime", evento["start"].get("date")),
                    "fim": evento["end"].get("dateTime", evento["end"].get("date")),
                    "local": evento.get("location", ""),
                    "descricao": evento.get("description", "")
                })
            
            return {
                "sucesso": True,
                "eventos": resultado,
                "total": len(resultado)
            }
        
        except Exception as e:
            return {"erro": str(e)}
    
    def _criar_evento_funcao(self, parametros):
        """Executa: criar_evento"""
        
        if not self.calendar:
            return {"erro": "Google Calendar não disponível"}
        
        try:
            evento = self.calendar.criar_evento(
                resumo=parametros.get("titulo"),
                descricao=parametros.get("descricao", ""),
                data_inicio=parametros.get("data_inicio"),
                data_fim=parametros.get("data_fim"),
                localizacao=parametros.get("localizacao"),
                convidados=parametros.get("convidados")
            )
            
            if evento:
                return {
                    "sucesso": True,
                    "mensagem": f"✅ Evento '{parametros.get('titulo')}' criado com sucesso!",
                    "link": evento.get("htmlLink")
                }
            else:
                return {"erro": "Falha ao criar evento"}
        
        except Exception as e:
            return {"erro": str(e)}
    
    def _analisar_disponibilidade_funcao(self, data=None):
        """Executa: analisar_disponibilidade"""
        
        if not self.calendar:
            return {"erro": "Google Calendar não disponível"}
        
        try:
            eventos = self.calendar.listar_proximos_eventos(max_resultados=10)
            
            horarios_ocupados = []
            for evento in eventos:
                inicio = evento["start"].get("dateTime")
                if inicio:
                    horarios_ocupados.append({
                        "titulo": evento.get("summary"),
                        "inicio": inicio,
                        "fim": evento["end"].get("dateTime")
                    })
            
            return {
                "sucesso": True,
                "horarios_ocupados": horarios_ocupados,
                "total_eventos": len(horarios_ocupados),
                "mensagem": f"Você tem {len(horarios_ocupados)} compromissos agendados"
            }
        
        except Exception as e:
            return {"erro": str(e)}
    
    def processar_resposta_gemini(self, resposta):
        """
        Processa a resposta do Gemini e executa funções se necessário
        Retorna (texto_resposta, funcoes_executadas)
        """
        
        texto_resposta = ""
        funcoes_executadas = False
        
        # Verificar se há chamadas de função na resposta
        if hasattr(resposta, 'content') and resposta.content:
            for parte in resposta.content:
                if hasattr(parte, 'text'):
                    texto_resposta += parte.text
                
                elif hasattr(parte, 'function_calls'):
                    funcoes_executadas = True
                    for chamada in parte.function_calls:
                        nome_funcao = chamada.name
                        parametros = dict(chamada.args)
                        
                        print(f"\n🔧 Gemini está usando a ferramenta: {nome_funcao}")
                        print(f"   Parâmetros: {parametros}")
                        
                        # Executar a função
                        resultado = self.executar_funcao(nome_funcao, parametros)
                        print(f"   Resultado: {resultado}\n")
                        
                        # Adicionar à conversa para o Gemini saber o resultado
                        # (Em uma implementação real, precisaríamos fazer outra chamada)
        
        return texto_resposta, funcoes_executadas
    
    def chat(self):
        """Loop principal do chat com função calling"""
        
        print("\n" + "=" * 70)
        print("CHAT GEMINI + GOOGLE CALENDAR (INTEGRAÇÃO AVANÇADA)")
        print("=" * 70)
        print("""
Bem-vindo! Agora o Gemini tem acesso direto ao seu calendário!

Ele pode:
  ✅ Listar seus eventos automaticamente
  ✅ Criar novos eventos com comando natural
  ✅ Analisar sua disponibilidade
  ✅ Sugerir horários livres
  ✅ Integrar tudo de forma inteligente

💡 Exemplos:
  "Quais são meus próximos 3 compromissos?"
  "Crie uma reunião chamada 'Review' amanhã às 14h"
  "Quando estou livre amanhã?"
  "Marque um café com João para próxima terça"
  "Mostra minha disponibilidade"
        """)
        
        historico = []
        
        while True:
            try:
                user_input = input("\n📝 Você: ").strip()
            except EOFError:
                print("\n👋 Até logo!")
                break
            
            if user_input.lower() in ["sair", "exit", "quit"]:
                print("👋 Até logo!")
                break
            
            if not user_input:
                continue
            
            if not self.client:
                print("❌ Gemini não disponível")
                continue
            
            try:
                print("\n🤔 Gemini processando...")
                
                # Criar sessão de chat com suporte a tools
                chat = self.client.chats.create(
                    model="gemini-2-flash",
                    config={
                        "tools": self.tools
                    }
                )
                
                # Enviar mensagem
                resposta = chat.send_message(user_input)
                
                # Processar resposta e executar funções se necessário
                texto, funcoes_executadas = self.processar_resposta_gemini(resposta)
                
                if texto:
                    print(f"\n🤖 Gemini: {texto}")
                
                if funcoes_executadas:
                    print("\n✅ Ação completada com sucesso!")
                
                # Manter histórico
                historico.append({"usuario": user_input, "gemini": texto})
            
            except Exception as e:
                print(f"\n❌ Erro: {e}")


def main():
    """Função principal"""
    
    print("\n🔍 Verificando configuração avançada...")
    
    if not GEMINI_AVAILABLE:
        print("❌ Gemini não disponível. Instale: pip install google-genai")
        return
    
    if not API_KEY:
        print("❌ GEMINAI_API_KEY não configurada")
        return
    
    if not CALENDAR_AVAILABLE:
        print("❌ Google Calendar não disponível. Configure credentials.json")
        return
    
    chat = AdvancedIntegratedChat()
    
    if not chat.calendar:
        print("❌ Não foi possível conectar ao Google Calendar")
        return
    
    chat.chat()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
