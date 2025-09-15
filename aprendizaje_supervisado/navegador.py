from serpapi import GoogleSearch
from aprendizaje_no_supervisado.navegador_aprendizaje import aprender_de_google
from core.voz import hablar
from database.consultas import almacenar_aprendizaje
from dotenv import load_dotenv
import os

# Carga las variables del archivo .env
load_dotenv()

NAVEGADOR_API_KEY = os.getenv("NAVEGADOR")

def buscar_con_serpapi(consulta):
    params = {
        "engine": "google",
        "q": consulta,
        "api_key": NAVEGADOR_API_KEY,
        "hl": "es"  # Para que la respuesta esté en españo
    }

    try:
        search = GoogleSearch(params)
        resultados = search.get_dict()

        respuesta = None

        if "answer_box" in resultados:
            answer_box = resultados["answer_box"]
            respuesta = (
                answer_box.get("answer") or
                answer_box.get("snippet") or
                ' '.join(answer_box.get("highlighted_words", []))
            )
        
        if not respuesta and "organic_results" in resultados:
            respuesta = resultados["organic_results"][0].get("snippet")

        if not respuesta:
            respuesta = "No encontré una respuesta clara en Google."

        hablar(respuesta)

        # Aprender la respuesta
        almacenar_aprendizaje("supervisado", consulta, respuesta)
        aprender_de_google(consulta, respuesta)

        return respuesta
    
    except Exception as e:
        print(f"[Error SerpAPI] {e}")
        hablar("Ocurrió un error al buscar en Google.")
        return None

