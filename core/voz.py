from gtts import gTTS
import playsound
from utils import terminaciones
import os
import uuid
import speech_recognition as sr
from config import idioma_gtts  # Importar idioma desde config

idioma_actual = "es-ES"  # Puedes iniciar en español

# Variables globales
recognizer = sr.Recognizer()
assistant_name = "yarvis"

def hablar(texto, idioma=idioma_gtts):
    tts = gTTS(text=texto, lang=idioma) # Convertir el texto a voz
    nombre_archivo = f"voz_{uuid.uuid4()}.mp3" # Crear un nombre de archivo único
    tts.save(nombre_archivo) # Guardar el archivo de audio
    playsound.playsound(nombre_archivo) # Reproducir el archivo de audio
    os.remove(nombre_archivo) # Eliminar el archivo de audio después de reproducirlo

def escuchar_comando():
    from config import idioma_actual  # Se importa aquí para tomar la última versión
    with sr.Microphone() as source: # Inicializar el micrófono
        recognizer.adjust_for_ambient_noise(source, duration=1) # Ajustar el ruido ambiental y le pasamos el tiempo
        comando_completo = ""
        while True:
            try:
                print("Escuchando...")
                recognizer.pause_threshold = 1.2
                audio = recognizer.listen(source, timeout=None, phrase_time_limit=None)
                comando = recognizer.recognize_google(audio, language=idioma_actual).lower()
                print(f"Capturado: {comando}")

                for fin in sorted(terminaciones, key=len, reverse=True):
                    if comando.endswith(fin):
                        comando = comando[:-len(fin)].strip()
                        break
                    return comando

                comando_completo += " " + comando

            except sr.UnknownValueError:
                hablar("No entendí eso. Repite por favor.")
            except sr.RequestError:
                hablar("Hay un problema de conexión con el servicio de reconocimiento.")
                break
        
        comando_final = comando_completo.strip()

        for fin in terminaciones:
            if comando_final.endswith(fin):
                comando_final = comando_final[: -len(fin)].strip()

        return comando_final

def escuchar_comando_corto():
    from config import idioma_actual
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            comando = recognizer.recognize_google(audio, language=idioma_actual).lower()
            return comando
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            return ""