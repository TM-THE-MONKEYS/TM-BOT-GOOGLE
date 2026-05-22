# 🚀 GUIA RÁPIDO - Python-Gemini

## ⚡ Primeiros Passos

### 1️⃣ Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Configurar API Key (Opcional para teste)
Edite o arquivo `.env` ou `.venv/.env`:
```
GEMINAI_API_KEY=sua_chave_aqui
```

### 3️⃣ Testar o Projeto
```bash
python test_simple.py
```

## 📱 Usar o Chat com Gemini

```bash
python run_chat.py
```

Experimente perguntas como:
- "Olá!"
- "Como começar com Python?"
- "Explique o que é IA"

## 📅 Usar Google Calendar

1. **Obter credenciais:**
   - Acesse https://console.cloud.google.com/
   - Crie um projeto e habilite Google Calendar API
   - Crie credenciais OAuth2 (Desktop App)
   - Baixe o JSON e renomeie para `credentials.json` na raiz

2. **Usar no código:**
   ```python
   from google_calendar import GoogleCalendarIntegration
   
   agenda = GoogleCalendarIntegration()
   eventos = agenda.listar_proximos_eventos(5)
   ```

## 🧪 Testes Disponíveis

| Comando | Descrição |
|---------|-----------|
| `python test_simple.py` | Validação rápida |
| `python test_unittest.py` | Testes unitários |
| `python example_calendar.py` | Demonstração Calendar |

## 📁 Estrutura

```
python-gemini/
├── app_console.py           ← Chat com Gemini
├── google_calendar.py       ← Integração Calendar
├── run_chat.py             ← Execute para conversar
├── test_simple.py          ← Teste rápido
├── test_unittest.py        ← Testes automáticos
├── example_calendar.py     ← Exemplos de Calendar
├── requirements.txt        ← Dependências
├── README.md              ← Documentação completa
└── .venv/                 ← Ambiente virtual
```

## ✅ Checklist de Uso

- [ ] Instalar dependências: `pip install -r requirements.txt`
- [ ] Configurar `.env` com chave Gemini (opcional)
- [ ] Executar testes: `python test_simple.py`
- [ ] Testar chat: `python run_chat.py`
- [ ] (Opcional) Configurar Google Calendar com `credentials.json`

## 🆘 Erros Comuns

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | Execute: `pip install -r requirements.txt` |
| `GEMINAI_API_KEY não encontrada` | Configure em `.env` (não é obrigatório) |
| `credentials.json não encontrado` | Baixe do Google Cloud Console |

## 📞 Suporte

Veja `README.md` para documentação completa e troubleshooting detalhado.
