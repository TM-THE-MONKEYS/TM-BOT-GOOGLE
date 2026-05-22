#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
INTEGRAÇÃO BÁSICA: Gemini + Google Calendar
O Gemini entende comandos de calendário e os executa automaticamente
"""

import sys
import os
from pathlib import Path
from datetime import datetime, timedelta
import re

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
load_dotenv()

# Importar módulos
try:
    from google import genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

try:
    from google_calendar import GoogleCalendarIntegration
    CALENDAR_AVAILABLE = True
except ImportError:
    CALENDAR_AVAILABLE = False

API_KEY = os.getenv("GEMINAI_API_KEY")


class IntegratedChatBasic:
    """Chat Gemini integrado com Google Calendar (versão básica)"""
    
    def __init__(self):
        self.client = None
        self.chat_session = None
        self.calendar = None
        
        # Inicializar Gemini
        if GEMINI_AVAILABLE and API_KEY:
            try:
                self.client = genai.Client(api_key=API_KEY)
                self.chat_session = self.client.chats.create(model="gemini-2-flash")
            except Exception as e:
                print(f"⚠️  Erro ao inicializar Gemini: {e}")
        
        # Inicializar Google Calendar
        if CALENDAR_AVAILABLE:
            try:
                self.calendar = GoogleCalendarIntegration()
                print("✓ Google Calendar conectado!")
            except Exception as e:
                print(f"⚠️  Erro ao conectar ao Google Calendar: {e}")
    
    def processar_comando_calendario(self, mensagem_usuario):
        """
        Processa comandos de calendário reconhecidos
        Retorna (executado, resultado)
        """
        
        mensagem = mensagem_usuario.lower()
        
        # Comando 1: Listar eventos
        if any(word in mensagem for word in ["listar", "mostrar", "próximos", "events", "agenda"]):
            if self.calendar:
                try:
                    eventos = self.calendar.listar_proximos_eventos(max_resultados=5)
                    if eventos:
                        resultado = "📅 Seus próximos eventos:\n\n"
                        for i, evento in enumerate(eventos, 1):
                            inicio = evento["start"].get("dateTime", evento["start"].get("date"))
                            titulo = evento.get("summary", "Sem título")
                            resultado += f"{i}. {titulo}\n   📍 {inicio}\n"
                        return True, resultado
                    else:
                        return True, "ℹ️  Nenhum evento futuro encontrado."
                except Exception as e:
                    return True, f"❌ Erro ao listar eventos: {e}"
        
        # Comando 2: Criar evento
        if any(word in mensagem for word in ["criar", "agendar", "marcar", "novo evento", "create event"]):
            if self.calendar:
                try:
                    # Tentar extrair informações da mensagem
                    resultado = self._criar_evento_interativo()
                    return True, resultado
                except Exception as e:
                    return True, f"❌ Erro ao criar evento: {e}"
        
        # Comando 3: Horários disponíveis
        if any(word in mensagem for word in ["disponível", "horário livre", "quando", "disponibilidade"]):
            if self.calendar:
                try:
                    resultado = self._analisar_horarios_disponiveis()
                    return True, resultado
                except Exception as e:
                    return True, f"❌ Erro ao analisar horários: {e}"
        
        return False, None
    
    def _criar_evento_interativo(self):
        """Cria um evento interativamente"""
        
        print("\n" + "=" * 60)
        print("CRIAR NOVO EVENTO")
        print("=" * 60)
        
        resumo = input("📌 Título do evento: ").strip()
        if not resumo:
            return "❌ Título é obrigatório"
        
        descricao = input("📝 Descrição (opcional): ").strip() or ""
        localizacao = input("📍 Local (opcional): ").strip() or ""
        
        # Data e hora
        print("\n📅 Data e Hora:")
        dias_offset = input("  Quantos dias a partir de hoje? (padrão: 1): ").strip()
        try:
            dias_offset = int(dias_offset) if dias_offset else 1
        except ValueError:
            dias_offset = 1
        
        hora_inicio = input("  Hora de início (HH:MM, padrão: 14:00): ").strip() or "14:00"
        duracao = input("  Duração em minutos (padrão: 60): ").strip()
        try:
            duracao = int(duracao) if duracao else 60
        except ValueError:
            duracao = 60
        
        # Montar datas
        data_base = datetime.now() + timedelta(days=dias_offset)
        try:
            hora_h, hora_m = map(int, hora_inicio.split(":"))
            data_inicio = data_base.replace(hour=hora_h, minute=hora_m, second=0)
            data_fim = data_inicio + timedelta(minutes=duracao)
        except ValueError:
            return "❌ Formato de hora inválido (use HH:MM)"
        
        # Convidados
        convidados_str = input("  Convidados (emails separados por vírgula, opcional): ").strip()
        convidados = [e.strip() for e in convidados_str.split(",")] if convidados_str else None
        
        # Criar evento
        try:
            evento = self.calendar.criar_evento(
                resumo=resumo,
                descricao=descricao,
                data_inicio=data_inicio.isoformat(),
                data_fim=data_fim.isoformat(),
                localizacao=localizacao if localizacao else None,
                convidados=convidados
            )
            
            if evento:
                return f"✅ Evento '{resumo}' criado com sucesso!\n🔗 Link: {evento.get('htmlLink')}"
            else:
                return "❌ Erro ao criar evento"
        except Exception as e:
            return f"❌ Erro: {e}"
    
    def _analisar_horarios_disponiveis(self):
        """Analisa horários disponíveis no calendário"""
        
        try:
            eventos = self.calendar.listar_proximos_eventos(max_resultados=10)
            
            if not eventos:
                return "✅ Seu calendário está livre! Todos os horários estão disponíveis."
            
            # Analisar horários ocupados
            horarios_ocupados = []
            for evento in eventos:
                inicio = evento["start"].get("dateTime")
                if inicio:
                    try:
                        dt = datetime.fromisoformat(inicio.replace("Z", "+00:00"))
                        horarios_ocupados.append((dt, evento.get("summary")))
                    except:
                        pass
            
            if horarios_ocupados:
                resultado = "📊 Análise de Disponibilidade:\n\n"
                resultado += "⏰ Horários ocupados:\n"
                for dt, titulo in sorted(horarios_ocupados):
                    resultado += f"  • {dt.strftime('%d/%m %H:%M')} - {titulo}\n"
                resultado += "\n✅ Você tem horários livres para novos compromissos!"
                return resultado
            else:
                return "✅ Nenhum evento encontrado. Seu calendário está livre!"
        
        except Exception as e:
            return f"❌ Erro ao analisar: {e}"
    
    def chat(self):
        """Loop principal do chat integrado"""
        
        print("\n" + "=" * 70)
        print("CHAT GEMINI + GOOGLE CALENDAR (INTEGRAÇÃO BÁSICA)")
        print("=" * 70)
        print("""
Bem-vindo! Você pode:
  • Conversar normalmente comigo
  • Pedir para listar seus eventos: "mostra meus próximos eventos"
  • Criar novos eventos: "cria um evento"
  • Ver horários disponíveis: "quando estou disponível?"
  • Digitar 'sair' para encerrar

💡 Exemplos de comandos:
  "Liste meus próximos compromissos"
  "Marque uma reunião para amanhã"
  "Qual é meu horário livre?"
        """)
        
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
            
            # Tentar processar como comando de calendário
            executado, resultado = self.processar_comando_calendario(user_input)
            
            if executado and resultado:
                print(f"\n🤖 Assistente: {resultado}")
                continue
            
            # Se não foi comando de calendário, usar Gemini
            if self.chat_session:
                try:
                    print("\n🤔 Gemini pensando...")
                    response = self.chat_session.send_message(user_input)
                    resposta_texto = getattr(response, 'text', None) or str(response)
                    print(f"\n🤖 Gemini: {resposta_texto}")
                except Exception as e:
                    print(f"\n❌ Erro: {e}")
            else:
                print(f"\n🤖 Gemini: [Modo simulado] {user_input}")


def main():
    """Função principal"""
    
    print("\n🔍 Verificando configuração...")
    
    if not GEMINI_AVAILABLE:
        print("❌ Gemini não disponível. Instale: pip install google-genai")
        return
    
    if not API_KEY:
        print("⚠️  GEMINAI_API_KEY não configurada. Funcionará em modo limitado.")
    
    if not CALENDAR_AVAILABLE:
        print("⚠️  Google Calendar não disponível.")
    
    chat = IntegratedChatBasic()
    
    if not chat.calendar:
        print("❌ Integração com Google Calendar falhou. Configure credentials.json")
        return
    
    chat.chat()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
