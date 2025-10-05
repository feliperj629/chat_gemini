import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configura a API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chave da API não encontrada!")

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash-image')

def teste_rapido():
    """Teste rápido com uma imagem da local"""
    print("🤖 Teste Rápido - Gemini 2.5 Flash Image")
    print("=" * 50)
    
    # Caminho para uma imagem local (ajuste conforme necessário)
    caminho_imagem = "imgs/teste2.jpg"  # ou .png, .gif, etc.
    
    if os.path.exists(caminho_imagem):
        try:
            imagem = Image.open(caminho_imagem)
            
            print(f"Analisando imagem local: {caminho_imagem}")
            print("Resposta: ", end="", flush=True)
            
            # Analisa a imagem
            resultado = model.generate_content([
                "Descreva esta imagem. O que você vê?",
                imagem
            ])
            
            print(resultado.text)
            print()
            
        except Exception as e:
            print(f"Erro ao analisar imagem local: {e}")
    else:
        print(f"Arquivo {caminho_imagem} não encontrado.")
        print("💡 Dica: Coloque uma imagem na pasta do projeto e ajuste o caminho.")


if __name__ == "__main__":
    teste_rapido()
