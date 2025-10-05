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

try:
    print("=== MODO STREAM (Transmissão em tempo real) ===")
    print("Gemini: ", end="", flush=True)
    
    # Modo stream - recebe a resposta conforme é gerada
    response = model.generate_content(
        "Explique como a IA funciona em poucas palavras",
        stream=True
    )
    
    # Imprime cada parte da resposta conforme chega
    for chunk in response:
        print(chunk.text, end="", flush=True)
    
except Exception as e:
    print(f"Erro ao comunicar com o Gemini: {e}")
    print("Verifique se:")
    print("     1. A chave da API está correta no arquivo .env")
    print("     2. Você tem acesso à API do Google Gemini")
    print("     3. Sua conexão com a internet está funcionando")