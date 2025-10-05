import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configura a API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chave da API não encontrada! Verifique se o arquivo .env existe e contém GEMINI_API_KEY")

genai.configure(api_key=api_key)
# model = genai.GenerativeModel('gemini-2.5-pro')
model = genai.GenerativeModel('gemini-2.5-flash')


# Inicia o chat - o histórico é gerenciado automaticamente pelo Gemini
chat = model.start_chat(history=[])

print("🤖 Chat com Gemini - Modo Stream com Histórico Automático")
print("     Digite 'sair' para encerrar")
print("     Digite 'limpar' para limpar o histórico")
print("     Digite 'mostrar' para exibir o histórico atual da conversa")
print("*"*60)

try:
    while True:
        print("\n" + "="*60)
        pergunta = input("👤 Você: ")
        
        # Comandos especiais
        if pergunta.lower() == 'sair':
            print("👋 Até logo!")
            break
        elif pergunta.lower() == 'limpar':
            chat = model.start_chat(history=[])  # Reinicia o chat com histórico vazio
            print("🧹 Histórico limpo!")
            continue
        elif pergunta.lower() == 'mostrar':
            print("🔍 Exibindo histórico: \n")
            print(chat.history)
            continue
        elif pergunta.strip() == '':
            print("❓ Digite uma pergunta válida!")
            continue
        
        print("🤖 Gemini: ", end="", flush=True)
        
        try:
            # Envia mensagem - o histórico é mantido automaticamente pelo chat.send_message()
            response = chat.send_message(
                pergunta + " Responda de forma curta e objetiva.",
                stream=True
            )
            
            # Coleta a resposta completa para exibir
            resposta_completa = ""
            for chunk in response:
                if hasattr(chunk, 'parts') and chunk.parts and chunk.parts[0].text:
                    texto_chunk = chunk.parts[0].text
                    resposta_completa += texto_chunk
                    
                    # Stream com delay
                    for char in texto_chunk:
                        print(char, end="", flush=True)
                        time.sleep(0.03)  # Delay de 30ms entre caracteres
            
            if not resposta_completa.strip():
                print("❌ Resposta bloqueada pelos filtros de segurança.")
                print("💡 Tente reformular sua pergunta.")
            
            print()
            
        except Exception as e:
            print(f"\n❌ Erro na resposta: {e}")
            if "finish_reason" in str(e) or "Part" in str(e):
                print("🚫 Resposta bloqueada pelos filtros de segurança.")
                print("💡 Reformule sua pergunta de forma mais neutra.")
            else:
                print("🔧 Erro técnico. Tente novamente.")


except Exception as e:
    print(f"Erro ao comunicar com o Gemini: {e}")