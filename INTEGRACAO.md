# 🚀 INTEGRAÇÕES GEMINI + GOOGLE CALENDAR

Seu projeto agora tem **duas integrações poderosas**!

## 📊 Comparação das Integrações

| Aspecto | Básica | Avançada |
|--------|--------|----------|
| **Arquivo** | `integrated_chat.py` | `advanced_integrated_chat.py` |
| **Reconhecimento de Comandos** | ✅ Simples (regex) | ✅ Natural (IA) |
| **Automação** | ⚠️ Semi-automática | ✅ Totalmente automática |
| **Function Calling** | ❌ Não | ✅ Sim (tipo ChatGPT) |
| **Complexidade** | ⭐ Fácil | ⭐⭐⭐ Avançada |
| **Recomendada para** | Iniciantes | Produção |

---

## 1️⃣ INTEGRAÇÃO BÁSICA

### 📌 O que faz

Gemini entende **comandos simples** e os executa:

```
Você: "Listar meus eventos"
Assistente: "Aqui estão seus próximos 5 eventos..."

Você: "Cria um evento"
Assistente: "Vou guiar você passo a passo"
```

### 🚀 Como usar

```bash
python integrated_chat.py
```

### 💬 Exemplos de Comandos

```
"Mostra meus próximos compromissos"
"Cria um evento"
"Quando estou disponível?"
"Liste meus eventos"
"Qual é meu horário livre?"
```

### 🎯 Vantagens
- ✅ Fácil de entender
- ✅ Rápido de executar
- ✅ Bom para aprender
- ✅ Menos requisições à API

### ⚠️ Limitações
- ❌ Reconhecimento limitado de comandos
- ❌ Requer confirmações manuais
- ❌ Menos inteligente

---

## 2️⃣ INTEGRAÇÃO AVANÇADA (Function Calling)

### 📌 O que faz

Gemini **entende linguagem natural** e **usa ferramentas automaticamente**:

```
Você: "Marque uma reunião com João amanhã às 2pm"
Assistente: 🔧 [Usando função: criar_evento]
Assistente: "✅ Reunião criada para amanhã às 14h!"

Você: "Qual é meu horário livre?"
Assistente: 🔧 [Usando função: analisar_disponibilidade]
Assistente: "Você tem horários livres pela manhã..."
```

### 🚀 Como usar

```bash
python advanced_integrated_chat.py
```

### 💬 Exemplos de Comandos

```
"Crie uma reunião chamada 'Review' amanhã às 14h com João"
"Meus próximos 3 compromissos"
"Quando eu estou livre na próxima segunda?"
"Marca um café com o cliente para terça?"
"Qual é meu horário mais ocupado?"
"Cria um evento em 3 dias"
```

### 🎯 Vantagens
- ✅ Entende linguagem natural perfeita
- ✅ Executa automaticamente
- ✅ Muito mais inteligente
- ✅ Similar a ChatGPT com plugins
- ✅ Menos interações do usuário

### ⚠️ Considerações
- ⏱️ Mais requisições à API
- 💰 Custo levemente maior
- 🔄 Melhor para automação completa

---

## 📋 Ferramentas (Functions) Disponíveis

### Ferramenta 1: `listar_eventos`
**O que faz:** Lista próximos eventos

**Exemplo:**
```python
Gemini: "Mostra meus próximos 5 eventos"
Resultado: [Lista com 5 eventos]
```

**Parâmetros:**
- `quantidade`: Número de eventos (padrão: 5)

---

### Ferramenta 2: `criar_evento`
**O que faz:** Cria novo evento no calendário

**Exemplo:**
```python
Gemini: "Crie uma reunião chamada 'Reunião 1:1' amanhã às 14h"
Resultado: ✅ Evento criado e link gerado
```

**Parâmetros:**
- `titulo` ⭐ Obrigatório - Nome do evento
- `data_inicio` ⭐ Obrigatório - Início (ISO 8601)
- `data_fim` ⭐ Obrigatório - Fim (ISO 8601)
- `descricao` - Descrição do evento
- `localizacao` - Local
- `convidados` - Lista de emails

---

### Ferramenta 3: `analisar_disponibilidade`
**O que faz:** Analisa horários disponíveis

**Exemplo:**
```python
Gemini: "Qual é meu horário livre?"
Resultado: "Você tem horários livres pela manhã..."
```

**Parâmetros:**
- `data` - Data específica (opcional)

---

## 🔄 Fluxo de Execução

### Integração Básica
```
Usuario Input
     ↓
Verificar palavras-chave (regex)
     ↓
Executar comando se reconhecido
     ↓
Caso contrário → Enviar para Gemini
     ↓
Resposta do Gemini
```

### Integração Avançada
```
Usuario Input
     ↓
Enviar para Gemini com TOOLS disponíveis
     ↓
Gemini decide usar ferramenta? (AI decision)
     ↓
SIM → Executar ferramenta
       ↓
       Retornar resultado
       ↓
       Gemini responde com contexto
     ↓
Gemini resposta final
```

---

## 🎓 Como Escolher?

### Use **Integração Básica** se:
- ✅ Está começando
- ✅ Quer entender como funciona
- ✅ Tem orçamento limitado
- ✅ Precisa de resposta rápida
- ✅ Usando em hobby/teste

### Use **Integração Avançada** se:
- ✅ Quer máxima automação
- ✅ Está em produção
- ✅ Orçamento não é problema
- ✅ Quer melhor UX
- ✅ Precisa de system robusto

---

## 🧪 Testar Ambas

### Lado a lado
```bash
# Terminal 1 - Básica
python integrated_chat.py

# Terminal 2 - Avançada (em outro terminal)
python advanced_integrated_chat.py
```

### Comparar respostas
Faça a mesma pergunta nas duas e compare!

---

## 📝 Exemplo de Conversa

### Integração Básica
```
Você: "Cria um evento"
Assistente: 
  📌 Título do evento: Reunião
  📝 Descrição: Discussão do projeto
  📍 Local: Escritório
  ... (vários passos)
✅ Evento criado!
```

### Integração Avançada
```
Você: "Crie uma reunião chamada 'Discussão' amanhã às 15h na sala A"
Assistente: 🔧 [Usando função: criar_evento]
✅ Reunião criada para amanhã às 15h!
```

---

## 🚀 Próximos Passos

1. **Testar a Básica**
   ```bash
   python integrated_chat.py
   ```

2. **Testar a Avançada**
   ```bash
   python advanced_integrated_chat.py
   ```

3. **Escolher a melhor** para seu caso de uso

4. **Estender as ferramentas** - Adicione mais funções!

---

## 🔧 Estender com Novas Ferramentas

### Exemplo: Deletar evento

```python
# Em _definir_ferramentas()
{
    "type": "FUNCTION",
    "function": {
        "name": "deletar_evento",
        "description": "Deleta um evento pelo título",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "titulo": {
                    "type": "STRING",
                    "description": "Título do evento a deletar"
                }
            },
            "required": ["titulo"]
        }
    }
}

# Em executar_funcao()
elif nome_funcao == "deletar_evento":
    return self._deletar_evento_funcao(parametros)
```

---

## 📚 Documentação Completa

- [README.md](README.md) - Visão geral do projeto
- [QUICKSTART.md](QUICKSTART.md) - Guia rápido
- [GOOGLE_CALENDAR_SETUP.md](GOOGLE_CALENDAR_SETUP.md) - Setup do calendário

---

## 🎉 Resumo

Você agora tem:
- ✅ Chat integrado com Gemini
- ✅ Controle do Google Calendar via IA
- ✅ Duas versões (básica e avançada)
- ✅ Pronto para usar!

**Divirta-se! 🚀**
