# 🔗 Links para Configurar Google Calendar

## ⚡ Links Rápidos

| Objetivo | Link |
|----------|------|
| 📊 Google Cloud Console | https://console.cloud.google.com/ |
| 📅 Google Calendar API | https://console.cloud.google.com/apis/library/calendar-json.googleapis.com |
| 📱 Seu Google Calendar | https://calendar.google.com/ |
| 🔐 Google OAuth Playground | https://developers.google.com/oauthplayground |
| 📚 Documentação API | https://developers.google.com/calendar/api |

---

## 🚀 Quick Start em 5 Minutos

### 1. Criar credentials.json

```
1️⃣  Acesse: https://console.cloud.google.com/
2️⃣  Clique em "Selecionar um Projeto" → "NOVO PROJETO"
3️⃣  Digite "Python-Gemini" → Criar
4️⃣  Aguarde alguns segundos
```

### 2. Ativar Google Calendar API

```
1️⃣  Acesse: https://console.cloud.google.com/apis/library/calendar-json.googleapis.com
2️⃣  Clique em "Ativar"
3️⃣  Aguarde
```

### 3. Criar Credenciais OAuth2

```
1️⃣  Vá em "Credenciais" (menu esquerdo)
2️⃣  "+ CRIAR CREDENCIAL"
3️⃣  "Identificação de usuário final"
4️⃣  "Aplicação de desktop"
5️⃣  Clique em "Criar"
```

### 4. Baixar arquivo

```
1️⃣  Clique no botão de download (↓)
2️⃣  Renomeie para: credentials.json
3️⃣  Coloque em: c:\Users\stefa\Desktop\python-gemini\
```

### 5. Executar teste

```bash
python test_google_calendar.py
```

---

## 📖 Instruções Detalhadas

### Para Iniciantes:

1. **Google Cloud Console** - Seu painel de controle
   - Crie projetos
   - Ative APIs
   - Gere credenciais
   - Link: https://console.cloud.google.com/

2. **OAuth2 (Autorização)**
   - Permite que seu app acesse seu Google Calendar
   - Primeira execução: navegador abrirá para autorizar
   - Depois: token.json salvo automaticamente

3. **credentials.json**
   - Arquivo com sua chave privada
   - NUNCA compartilhe ou faça upload
   - Mantenha em .gitignore

---

## 🧪 Testar no Script Interativo

```bash
python test_google_calendar.py
```

Menu interativo com opções:
- ✅ Verificar Configuração
- ✅ Testar Autenticação
- ✅ Criar Evento de Teste
- ✅ Ver Instruções

---

## 🐛 Solução de Problemas

### "credentials.json não encontrado"
```
→ Certifique-se que o arquivo está em:
  c:\Users\stefa\Desktop\python-gemini\credentials.json
```

### "Erro de autenticação"
```
→ Primeira execução abre navegador para autenticação
→ Clique em "Autorizar"
→ Um arquivo token.json será criado
```

### "API não ativada"
```
→ Acesse: https://console.cloud.google.com/apis/library/calendar-json.googleapis.com
→ Clique em "Ativar"
→ Aguarde alguns segundos
```

---

## 📝 Estrutura de Arquivos (Após Setup)

```
python-gemini/
├── credentials.json        ← Baixado do Google Cloud
├── token.json             ← Criado automaticamente
├── test_google_calendar.py ← Script de teste
└── google_calendar.py     ← Seu módulo
```

---

## 🔒 Segurança

⚠️ **Importante:**
- NUNCA compartilhe credentials.json
- NUNCA faça push para GitHub
- Adicione ao .gitignore:

```
credentials.json
token.json
*.json  # Se apenas credenciais
```

---

## 💡 Depois de Configurar

### Testar via Script
```bash
python test_google_calendar.py
```

### Usar no seu código
```python
from google_calendar import GoogleCalendarIntegration

agenda = GoogleCalendarIntegration()
eventos = agenda.listar_proximos_eventos(5)
```

### Ver eventos em tempo real
https://calendar.google.com/

---

## 📞 Próximos Passos

1. ✅ Acessar Google Cloud Console
2. ✅ Criar projeto
3. ✅ Ativar Google Calendar API
4. ✅ Criar credenciais OAuth2
5. ✅ Baixar credentials.json
6. ✅ Executar test_google_calendar.py
7. ✅ Autorizar no navegador
8. ✅ Pronto! 🎉

