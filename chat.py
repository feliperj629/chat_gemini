import google.generativeai as genai
import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configura a API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chave da API não encontrada! Verifique se o arquivo .env existe e contém GEMINI_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-pro')
chat = model.start_chat(history=[])

try:
    # Primeira pergunta - MODO STREAM
    print("Usuário: Qual é a linguagem de programação mais popular em 2024?")
    print("Gemini: ", end="", flush=True)
    
    response = chat.send_message("Qual é a linguagem de programação mais popular em 2024?", stream=True)
    for chunk in response:
        print(chunk.text, end="", flush=True)
    
    print("\n\n" + "="*50)
    
    # Pergunta de acompanhamento - MODO STREAM
    print("\nUsuário: E quais são seus principais usos?")
    print("Gemini: ", end="", flush=True)
    
    response = chat.send_message("E quais são seus principais usos?", stream=True)
    for chunk in response:
        print(chunk.text, end="", flush=True)
    
    print("\n")
   
except Exception as e:
    print(f"Erro ao comunicar com o Gemini: {e}")
    print("Verifique se:")
    print("     1. A chave da API está correta no arquivo .env")
    print("     2. Você tem acesso à API do Google Gemini")
    print("     3. Sua conexão com a internet está funcionando")