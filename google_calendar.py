import datetime
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

class GoogleCalendarIntegration:
    # Definindo os escopos. 
    # 'calendar' permite ler e ESCREVER (criar/deletar) eventos.
    SCOPES = ["https://www.googleapis.com/auth/calendar"]

    def __init__(self, credentials_path="credentials.json", token_path="token.json"):
        self.credentials_path = credentials_path
        self.token_path = token_path
        self.service = self._authenticate()

    def _authenticate(self):
        """Cuida de toda a parte de login e geração de tokens de acesso."""
        creds = None
        if os.path.exists(self.token_path):
            creds = Credentials.from_authorized_user_file(self.token_path, self.SCOPES)
            
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_path):
                    raise FileNotFoundError(
                        f"Erro: O arquivo '{self.credentials_path}' não foi encontrado nesta pasta. "
                        "Baixe-o no console do Google Cloud antes de continuar."
                    )
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, self.SCOPES
                )
                creds = flow.run_local_server(port=0)
                
            with open(self.token_path, "w") as token:
                token.write(creds.to_json())

        # Conecta formalmente ao serviço do Google Agenda
        return build("calendar", "v3", credentials=creds)

    def listar_proximos_eventos(self, max_resultados=10):
        """Busca e exibe os próximos eventos agendados."""
        try:
            now = datetime.datetime.utcnow().isoformat() + "Z" # 'Z' indica formato UTC
            print(f"\n[Google Calendar] Buscando os próximos {max_resultados} eventos...")
            
            events_result = (
                self.service.events()
                .list(
                    calendarId="primary",
                    timeMin=now,
                    maxResults=max_resultados,
                    singleEvents=True,
                    orderBy="startTime",
                )
                .execute()
            )
            return events_result.get("items", [])
            
        except HttpError as error:
            print(f"Erro na API ao listar eventos: {error}")
            return []

    def criar_evento(self, resumo, descricao, data_inicio, data_fim, localizacao=None, convidados=None):
        """
        Cria um novo evento na agenda do usuário.
        Formatos de data esperados (String ISO 8601): 'YYYY-MM-DDTHH:MM:SS'
        Exemplo: '2026-05-25T14:30:00'
        """
        # Define o fuso horário padrão do sistema ou do seu projeto (Ex: América/Sao_Paulo)
        timezone = "America/Sao_Paulo"
        
        detalhes_evento = {
            'summary': resumo,
            'location': localizacao,
            'description': descricao,
            'start': {
                'dateTime': data_inicio,
                'timeZone': timezone,
            },
            'end': {
                'dateTime': data_fim,
                'timeZone': timezone,
            },
        }

        # Adiciona convidados se a lista for enviada (Ex: [{'email': 'amigo@email.com'}])
        if convidados:
            detalhes_evento['attendees'] = [{'email': email} for email in convidados]

        try:
            evento_criado = (
                self.service.events()
                .insert(calendarId="primary", body=detalhes_evento)
                .execute()
            )
            print(f"\n✓ Evento criado com sucesso!")
            print(f"Link do Evento: {evento_criado.get('htmlLink')}")
            return evento_criado
            
        except HttpError as error:
            print(f"Erro na API ao criar evento: {error}")
            return None


# ==========================================
# EXEMPLO PRÁTICO DE COMO USAR NO SEU PROJETO
# ==========================================
if __name__ == "__main__":
    # 1. Inicializa a integração (Se for a primeira vez, vai abrir o navegador)
    agenda = GoogleCalendarIntegration()

    # 2. Exemplo: Criando um novo evento na sua agenda
    # Agendando para o dia 25 de Maio de 2026 das 14:00 às 15:30
    print("\n--- Testando Criação de Evento ---")
    novo_evento = agenda.criar_evento(
        resumo="Reunião de Alinhamento do Projeto",
        descricao="Definição das próximas sprints de desenvolvimento.",
        data_inicio="2026-05-25T14:00:00",
        data_fim="2026-05-25T15:30:00",
        localizacao="Google Meet / Escritório Central",
        convidados=["parceiro_do_projeto@gmail.com"] # Opcional
    )

    # 3. Exemplo: Listando os eventos para confirmar
    print("\n--- Verificando Agenda ---")
    lista_eventos = agenda.listar_proximos_eventos(max_resultados=5)
    
    if not lista_eventos:
        print("Nenhum evento futuro encontrado.")
    else:
        for evento in lista_eventos:
            inicio = evento["start"].get("dateTime", evento["start"].get("date"))
            print(f"- {inicio} | {evento.get('summary')}")
