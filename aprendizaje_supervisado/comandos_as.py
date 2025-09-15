from random import choice
import config
from aprendizaje_no_supervisado.modelo import buscar_numero
from utils import saludar, despedir, palabras_clave_whatsapp, despertar, soluciones
from aprendizaje_supervisado import alarma, inteligencia, musica, navegador
from core.voz import escuchar_comando, hablar
from aprendizaje_no_supervisado.whatsapp_aprendizaje import enviar_mensaje_whatsapp
from aprendizaje_supervisado.matematicas.palabras import palabra_math
from aprendizaje_supervisado.matematicas import operaciones_math
from dotenv import load_dotenv
import os

# Carga las variables del archivo .env
load_dotenv()

# Definir las playlists de YouTube Music
CASUAL_PLAYLIST = os.getenv("MUSIC_CASUAL")
ENTRENAMIENTO_PLAYLIST = os.getenv("MUSIC_ENTRENAMIENTO")

playlists_youtube_music = {
    "casual": CASUAL_PLAYLIST,
    "entrenamiento": ENTRENAMIENTO_PLAYLIST
}

def comandos(comando, nombre_usuario):
    if "whatsapp" in comando.lower() or "ingresa a whatsapp" in comando.lower() or "entra a whatsapp" in comando.lower():  # Si el comando contiene whatsapp o ingresa a whatsapp
        comando = comando.lower().replace("whatsapp", "").replace("ingresa a whatsapp", "").replace("entra a whatsapp", "").strip()  # Normalizar el comando
        hablar(choice(soluciones))  # Preguntar qué mensaje quiere enviar
        comando = escuchar_comando()  # Escuchar el comando largo
        if any(palabra in comando for palabra in palabras_clave_whatsapp):
            numero, nombre_encontrado = buscar_numero(comando.lower())
            if numero:
                mensaje = comando.lower().replace(nombre_encontrado, "").strip()
                # Quitar todas las palabras clave
                for palabra in palabras_clave_whatsapp:
                    mensaje = mensaje.replace(palabra, "").strip()
                enviar_mensaje_whatsapp(numero, mensaje)
                return f"Mensaje enviado a {nombre_encontrado}"
            
            hablar("No encontré el nombre del destinatario en tu mensaje.")
            return "Destinatario no encontrado"
    
    if "hola" in comando.lower():
        respuesta = choice(saludar)
        hablar(respuesta) # Hablar el saludo
        return respuesta

    elif "reproducir" in comando or "reproduce" in comando or "pon" in comando: # Si el comando contiene reproducir
        comando = comando.lower().replace("reproducir", "").replace("reproduce", "").replace("pon", "").strip() # Normalizar el comando
        hablar("¿Qué quieres reproducir?") # Preguntar qué quiere reproducir
        comando = escuchar_comando() # Escuchar el comando largo

        if "carpeta" in comando or "playlist" in comando:
            for nombre, url in playlists_youtube_music.items():
                if nombre in comando:
                    musica.reproducir_playlist_youtube_music(url)
                    respuesta = f"Reproduciendo playlist {nombre}"
                    hablar(respuesta)
                    return respuesta
            respuesta = "No encontré esa playlist. Verifica que esté registrada."
            hablar(respuesta)

        elif "youtube music" in comando:
            cancion = comando.replace("youtube music", "").replace("reproducir", "").replace("reproduce", "").replace("pon", "").strip()
            musica.play_song(cancion)
            respuesta = f"Reproduciendo {cancion} en YouTube Music"
            hablar(respuesta)
            return respuesta

        else:
            cancion = comando.replace("reproducir", "").replace("reproduce", "").replace("pon", "").strip()
            musica.reproducir_en_youtube(cancion)
            respuesta = f"Reproduciendo {cancion} en YouTube"
            hablar(respuesta)
            return respuesta
        
    elif  any(palabra in comando for palabra in palabra_math):  # Si el comando contiene alguna palabra matemática
        if "modo calculadora" in comando:  # Si el comando contiene modo calculadora
            respuesta = operaciones_math.modo_calculadora()  # Activar modo calculadora
        for palabra in palabra_math:
            if palabra in comando:
                respuesta_comando = comando.lower().replace(palabra, "").strip()
                break  # ya encontramos una palabra, no necesitamos seguir
        respuesta = operaciones_math.comandos_math(respuesta_comando)

    elif "buscar" in comando or "investiga" in comando or "busca" in comando or "busca lo siguiente" in comando: # Si el comando contiene buscar
        consulta = comando.replace("buscar", "").replace("investiga", "").replace("busca", "").replace("busca lo siguiente", "").strip()
        if consulta: 
            comando = escuchar_comando()  # Escuchar el comando largo
            consulta = comando.replace("buscar", "").replace("investiga", "").replace("busca", "").replace("busca lo siguiente", "").strip()
            navegador.buscar_con_serpapi(consulta)

    elif "hora" in comando: # Si el comando contiene hora
        from core.asistente import obtener_hora_actual
        hora_actual = obtener_hora_actual() # Obtener la hora actual
        respuesta = f"La hora actual es {hora_actual}" # Hablar la hora actual
        hablar(respuesta)

    # Cambiar idioma a inglés
    elif "cambiar idioma a inglés" in comando:
        config.idioma_actual = "en-US"
        config.idioma_gtts = "en"
        respuesta = "Idioma cambiado a inglés"
        hablar(respuesta, idioma=config.idioma_gtts) # Hablar que se ha cambiado el idioma

    # Cambiar idioma a español
    elif "cambiar idioma a español" in comando:
        config.idioma_actual = "es-ES"
        config.idioma_gtts = "es"
        respuesta = "Idioma cambiado a español"
        hablar(respuesta, idioma=config.idioma_gtts) # Hablar que se ha cambiado el idioma

    elif "alarma" in comando:
        respuesta = alarma.establecer_alarma(comando)
        hablar(respuesta)

    elif "sigues ahí" in comando or "estás ahí" in comando:
        respuesta = choice(despertar)
        hablar(respuesta)

    elif "adiós" in comando or "salir" in comando: # Si el comando contiene adiós o salir   
        respuesta = choice(despedir)
        hablar(respuesta)

    else:
        # respuesta = inteligencia.responder_con_openai(comando)
        # hablar(respuesta)
        return ""