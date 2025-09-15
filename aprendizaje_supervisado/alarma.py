import threading
import time
from core.voz import hablar

def establecer_alarma(segundos):
    def sonar_alarma():
        time.sleep(segundos)
        hablar("¡Alarma! Ha pasado el tiempo establecido.")

    t = threading.Thread(target=sonar_alarma)
    t.start()