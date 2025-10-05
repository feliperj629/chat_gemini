# 🤖 Chat Interativo com Gemini

Um projeto de teste e experimentação para conhecer e brincar com chat interativo usando a API do Google Gemini.

## 📋 Descrição

Este repositório contém diferentes implementações de chat interativo utilizando a API do Google Gemini, incluindo funcionalidades como streaming em tempo real, histórico de conversas e diferentes configurações de segurança.

## ✨ Funcionalidades

- 🚀 **Streaming em tempo real** - Respostas aparecem conforme são geradas
- 💬 **Histórico de conversa** - Mantém contexto entre mensagens
- ⚙️ **Configurações flexíveis** - Diferentes níveis de filtros de segurança
- 🎨 **Interface amigável** - Comandos especiais e emojis
- 🔧 **Tratamento de erros** - Lida com respostas filtradas e problemas de conexão

## 📁 Estrutura do Projeto

```
chat_gemini/
├── chat.py                    # Chat básico com histórico
├── chat2.py                   # Comparação stream vs normal
├── chat_delay_hist.py         # Chat interativo com delay de digitação
├── stream_examples.py         # Exemplos avançados de streaming
├── .env                       # Arquivo de configuração (API Key)
├── .gitignore                # Arquivos ignorados pelo Git
└── README.md                  # Este arquivo
```

## 🚀 Instalação e Configuração

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd chat_gemini
```

### 2. Crie um ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale as dependências
```bash
pip install google-generativeai python-dotenv
```

### 4. Configure sua API Key
1. Obtenha uma chave da API no [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Edite o arquivo `.env`:
```env
GEMINI_API_KEY=sua_chave_aqui
```

## 🎯 Como Usar

### Chat Básico
```bash
python chat.py
```
- Chat simples com duas perguntas pré-definidas
- Demonstra streaming básico

### Chat Interativo
```bash
python chat_delay_hist.py
```
- Chat interativo completo
- Comandos disponíveis:
  - `sair` - Encerrar conversa
  - `limpar` - Limpar histórico
  - `mostrar` - Exibir histórico atual

### Comparação de Modos
```bash
python chat2.py
```
- Compara modo stream vs modo normal
- Demonstra diferenças na experiência do usuário

### Exemplos Avançados
```bash
python stream_examples.py
```
- Diferentes técnicas de streaming
- Stream com delay personalizado
- Chat com controle de parada

## 🔧 Comandos Especiais

### No Chat Interativo (`chat_delay_hist.py`)

| Comando | Descrição |
|---------|-----------|
| `sair` | Encerra a conversa |
| `limpar` | Limpa o histórico da sessão |
| `mostrar` | Exibe o histórico atual da conversa |

## ⚙️ Configurações

### Modelos Disponíveis
- `gemini-1.5-flash-001` - Modelo rápido e eficiente
- `gemini-2.5-pro` - Modelo mais avançado (requer acesso especial)

### Configurações de Segurança
Os arquivos incluem diferentes níveis de filtros de segurança:
- **Padrão**: Configurações originais do Gemini
- **Equilibrado**: `BLOCK_MEDIUM_AND_ABOVE`
- **Permissivo**: `BLOCK_ONLY_HIGH`

## 🐛 Solução de Problemas

### Erro: "Chave da API não encontrada"
- Verifique se o arquivo `.env` existe
- Confirme se `GEMINI_API_KEY` está definida corretamente

### Erro: "finish_reason: 1"
- Resposta bloqueada pelos filtros de segurança
- Reformule sua pergunta de forma mais neutra
- Evite temas sensíveis ou controversos

### Erro: "models/gemini-2.5-pro is not found"
- Use `gemini-1.5-flash-001` em vez de `gemini-2.5-pro`
- Verifique se você tem acesso ao modelo escolhido

## 📚 Exemplos de Uso

### Pergunta Simples
```
👤 Você: O que é Python?
🤖 Gemini: Python é uma linguagem de programação...
```

### Pergunta com Contexto
```
👤 Você: O que é Python?
🤖 Gemini: Python é uma linguagem de programação...

👤 Você: Quais são suas principais características?
🤖 Gemini: As principais características do Python são...
```

## 🤝 Contribuindo

Este é um projeto de aprendizado e experimentação. Sinta-se à vontade para:

- 🐛 Reportar bugs
- 💡 Sugerir melhorias
- 🚀 Adicionar novas funcionalidades
- 📖 Melhorar a documentação

## 📄 Licença

Este projeto é apenas para fins educacionais e de teste.

## 🔗 Links Úteis

- [Google AI Studio](https://makersuite.google.com/) - Obter API Key
- [Documentação Gemini API](https://ai.google.dev/docs) - Documentação oficial
- [Google Generative AI Python SDK](https://github.com/google/generative-ai-python) - SDK oficial

## 📞 Suporte

Se encontrar problemas ou tiver dúvidas:
1. Verifique a seção de [Solução de Problemas](#-solução-de-problemas)
2. Consulte a [documentação oficial](https://ai.google.dev/docs)
3. Abra uma issue neste repositório

---

**Divirta-se explorando o mundo da IA conversacional! 🎉**
