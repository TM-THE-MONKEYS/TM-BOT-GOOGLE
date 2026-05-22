# TM-BOT-GOOGLE

Bot inteligente de agendamentos via **WhatsApp**, powered by **Google Gemini** + **Google Calendar** + **Evolution API**.

## Arquitetura

```
WhatsApp → Evolution API → POST /webhook/whatsapp
                                ↓
                    LangChain Agent (Gemini)
                         ↓         ↓
              [listar_agenda] [verificar_horario_livre]
                                    ↓
                          [criar_agendamento]
                                    ↓
                        Google Calendar API
                                ↓
                    Evolution API → resposta ao cliente
```

## Estrutura do Projeto

```
python-gemini/
├── app/
│   ├── main.py                      # FastAPI app
│   ├── api/routes/webhook.py        # Webhook WhatsApp
│   ├── core/config.py               # Configurações
│   ├── schemas/whatsapp.py          # Modelos Evolution API
│   ├── services/
│   │   ├── ai/agent.py              # Agente LangChain + Gemini
│   │   ├── calendar/calendar_service.py
│   │   └── whatsapp/client.py       # Cliente Evolution API
│   └── agents/calendar_tools.py     # Tools do agente
├── app_console.py                   # Chat terminal (teste local)
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env.example
```

## Quick Start

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente

```bash
cp .env.example .env
# Edite .env com suas chaves
```

| Variável | Descrição |
|----------|-----------|
| `GEMINI_API_KEY` | Chave da API Gemini ([Google AI Studio](https://aistudio.google.com/)) |
| `EVOLUTION_API_URL` | URL da Evolution API (ex: `http://localhost:8080`) |
| `EVOLUTION_API_KEY` | Chave global da Evolution API |
| `EVOLUTION_INSTANCE` | Nome da instância WhatsApp |

### 3. Google Calendar

1. Crie um projeto no [Google Cloud Console](https://console.cloud.google.com/)
2. Ative a **Google Calendar API**
3. Crie credenciais OAuth2 (Aplicativo de Desktop)
4. Baixe o JSON como `credentials.json` na raiz
5. Adicione seu email em **Usuários de teste** na tela de consentimento OAuth
6. Na primeira execução, autorize no navegador (gera `token.json`)

### 4. Rodar com Docker

```bash
docker compose up -d
```

### 5. Conectar WhatsApp

1. Acesse `http://localhost:8080` (Evolution API)
2. Crie/conecte a instância e escaneie o QR Code
3. Configure o webhook apontando para `http://<seu-bot>:8000/webhook/whatsapp`

### 6. Testar localmente (sem WhatsApp)

```bash
python app_console.py
# ou
python test_calendar.py
python test_simple.py
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Status do bot |
| GET | `/webhook/health` | Health check |
| POST | `/webhook/whatsapp` | Recebe mensagens da Evolution API |

## Comandos WhatsApp

- `/reset`, `/limpar`, `/novo` — reinicia a conversa

## Testes

```bash
python test_simple.py
python test_unittest.py
python test_calendar.py
```

## Troubleshooting

### Quota Gemini esgotada (429)
Ative billing em [Google AI Studio](https://aistudio.google.com/) ou aguarde reset diário.

### Erro 403 OAuth Calendar
Adicione seu email em **APIs e Serviços → Tela de consentimento OAuth → Usuários de teste**.

### Webhook não alcança o bot (Docker)
Use `http://whatsapp-bot-agenda:8000/webhook/whatsapp` na rede Docker interna, ou `http://host.docker.internal:8000` no Windows.

## Repositório

[TM-THE-MONKEYS/TM-BOT-GOOGLE](https://github.com/TM-THE-MONKEYS/TM-BOT-GOOGLE)
