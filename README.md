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
├── chat.py                    # Chat básico com duas perguntas pré-definidas
├── chat2.py                   # Demonstração de streaming simples
├── chat_delay_hist.py         # Chat interativo completo com histórico ⭐
├── stream_examples.py         # Exemplos avançados de streaming
├── teste_imagem_simples.py   # Teste de análise de imagens com Gemini
├── imgs/                      # Pasta com imagens para teste
├── requirements.txt           # Dependências do projeto
├── .env                       # Arquivo de configuração (API Key)
├── .gitignore                # Arquivos ignorados pelo Git
├── venv/                     # Ambiente virtual Python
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
pip install -r requirements.txt
```
ou manualmente:
```bash
pip install google-generativeai python-dotenv pillow
```

### 4. Configure sua API Key
1. Obtenha uma chave da API no [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Edite o arquivo `.env`:
```env
GEMINI_API_KEY=sua_chave_aqui
```

## 🎯 Como Usar

> **💡 Dica**: O arquivo principal do projeto é `chat_delay_hist.py` - comece por ele!

### Chat Interativo Completo (Recomendado)
```bash
python chat_delay_hist.py
```
- **Arquivo principal do projeto** - Chat interativo completo
- Interface amigável com emojis e comandos especiais
- Comandos disponíveis:
  - `sair` - Encerrar conversa
  - `limpar` - Limpar histórico
  - `mostrar` - Exibir histórico atual da conversa
- Stream com delay de 30ms para simular digitação humana
- Usa modelo `gemini-2.5-flash` (rápido e eficiente)
- Tratamento robusto de erros e respostas filtradas

### Chat Básico
```bash
python chat.py
```
- Chat com duas perguntas pré-definidas sobre linguagens de programação
- Demonstra streaming básico com histórico automático
- Usa modelo `gemini-2.5-pro`

### Demonstração de Streaming
```bash
python chat2.py
```
- Demonstração simples de streaming
- Uma pergunta sobre IA com resposta em tempo real
- Usa modelo `gemini-2.5-pro`


### Exemplos Avançados de Streaming
```bash
python stream_examples.py
```
- 4 exemplos diferentes de streaming:
  1. Stream simples
  2. Stream com delay personalizado (20ms)
  3. Chat interativo com múltiplas perguntas
  4. Stream com controle de parada
- Usa modelo `gemini-2.5-pro`

### Análise de Imagens
```bash
python teste_imagem_simples.py
```
- Teste de análise de imagens com Gemini
- Usa modelo `gemini-2.5-flash-image`
- Analisa imagens locais da pasta `imgs/`
- Descreve o conteúdo das imagens automaticamente

## 🔧 Comandos Especiais

### No Chat Interativo (`chat_delay_hist.py`)

| Comando | Descrição |
|---------|-----------|
| `sair` | Encerra a conversa |
| `limpar` | Limpa o histórico da sessão |
| `mostrar` | Exibe o histórico atual da conversa |

## ⚙️ Configurações e Características Técnicas

### Modelos Utilizados
- `gemini-2.5-flash` - Modelo rápido usado no chat interativo principal
- `gemini-2.5-pro` - Modelo mais avançado usado nos exemplos e demos
- `gemini-2.5-flash-image` - Modelo especializado para análise de imagens

### Características Técnicas
- **Streaming**: Todos os arquivos usam streaming em tempo real
- **Histórico Automático**: Gerenciado automaticamente pelo Gemini API
- **Tratamento de Erros**: Verificação de respostas filtradas e problemas de conexão
- **Delay Personalizado**: Simulação de digitação humana (20-30ms por caractere)
- **Interface Amigável**: Emojis, comandos especiais e formatação clara
- **Análise de Imagens**: Suporte para análise de imagens locais com descrições automáticas

### Configurações de Segurança
- **Padrão**: Configurações originais do Gemini
- **Tratamento de Filtros**: Detecção e mensagens informativas para respostas bloqueadas

## 🐛 Solução de Problemas

### Erro: "Chave da API não encontrada"
- Verifique se o arquivo `.env` existe
- Confirme se `GEMINI_API_KEY` está definida corretamente

### Erro: "finish_reason: 1"
- Resposta bloqueada pelos filtros de segurança
- Reformule sua pergunta de forma mais neutra
- Evite temas sensíveis ou controversos

### Erro: "models/gemini-2.5-pro is not found"
- Use `gemini-2.5-flash` em vez de `gemini-2.5-pro`
- Verifique se você tem acesso ao modelo escolhido
- O modelo `gemini-2.5-pro` pode não estar disponível em todas as regiões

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
