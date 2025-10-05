import google.generativeai as genai
import os
import time
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configura a API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chave da API não encontrada! Verifique se o arquivo .env existe e contém GEMINI_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-pro')

def exemplo_stream_simples():
    """Exemplo básico de streaming"""
    print("=== EXEMPLO 1: Stream Simples ===")
    print("Pergunta: Como funciona a inteligência artificial?")
    print("Resposta: ", end="", flush=True)
    
    response = model.generate_content(
        "Como funciona a inteligência artificial?",
        stream=True
    )
    
    for chunk in response:
        print(chunk.text, end="", flush=True)
    print("\n")

def exemplo_stream_com_delay():
    """Exemplo de streaming com delay para simular digitação"""
    print("\n=== EXEMPLO 2: Stream com Delay ===")
    print("Pergunta: Explique machine learning")
    print("Resposta: ", end="", flush=True)
    
    response = model.generate_content(
        "Explique machine learning de forma simples",
        stream=True
    )
    
    for chunk in response:
        for char in chunk.text:
            print(char, end="", flush=True)
            time.sleep(0.02)  # Delay de 20ms entre caracteres
    print("\n")

def exemplo_stream_chat():
    """Exemplo de streaming em chat interativo"""
    print("\n=== EXEMPLO 3: Chat com Stream ===")
    chat = model.start_chat(history=[])
    
    perguntas = [
        "O que é Python?",
        "Quais são suas principais características?",
        "Dê um exemplo de código Python"
    ]
    
    for pergunta in perguntas:
        print(f"\nUsuário: {pergunta}")
        print("Gemini: ", end="", flush=True)
        
        response = chat.send_message(pergunta, stream=True)
        for chunk in response:
            print(chunk.text, end="", flush=True)
        print("\n")

def exemplo_stream_com_controle():
    """Exemplo de streaming com controle de parada"""
    print("\n=== EXEMPLO 4: Stream com Controle ===")
    print("Pergunta: Conte uma história curta")
    print("Resposta: ", end="", flush=True)
    
    response = model.generate_content(
        "Conte uma história curta sobre um robô",
        stream=True
    )
    
    contador = 0
    for chunk in response:
        print(chunk.text, end="", flush=True)
        contador += len(chunk.text)
        
        # Para após 200 caracteres para demonstração
        if contador > 200:
            print("\n[...continua...]")
            break
    print("\n")

if __name__ == "__main__":
    try:
        exemplo_stream_simples()
        exemplo_stream_com_delay()
        exemplo_stream_chat()
        exemplo_stream_com_controle()
        
    except Exception as e:
        print(f"Erro ao comunicar com o Gemini: {e}")
        print("Verifique se:")
        print("     1. A chave da API está correta no arquivo .env")
        print("     2. Você tem acesso à API do Google Gemini")
        print("     3. Sua conexão com a internet está funcionando")
