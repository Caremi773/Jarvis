import openai
from core.voz import hablar
from dotenv import load_dotenv
import os

# Carga las variables del archivo .env
load_dotenv()

# Configura la clave de API de OpenAI desde las variables de entorno
openai.api_key = os.getenv("OPEN_API_KEY")

def responder_con_openai(pregunta):
    try:
        respuesta = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": pregunta}]
        )
        texto = respuesta.choices[0].message.content.strip()
        if texto:  # Solo hablar si texto no está vacío
            hablar(texto)
        else:
            hablar("No obtuve respuesta de la inteligencia artificial.")
        return texto
    except Exception as e:
        print(f"[OpenAI] Error: {e}")
        hablar("Hubo un problema al consultar la inteligencia artificial.")
        return None