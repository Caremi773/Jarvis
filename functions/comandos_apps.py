from core.voz import hablar
from functions.funciones import abrir_aplicacion_por_comando
from functions.online_ops import find_my_ip, get_latest_news, get_weather_report, search_on_google, search_on_wikipedia

def comandos(comando, nombre_usuario):
    if any(palabra in comando for palabra in ["abrir", "inicia", "ejecuta, abré", "abre"]):
        return abrir_aplicacion_por_comando(comando)
    elif "dirección ip" in comando:
        return find_my_ip()

    elif "noticias" in comando:
        return get_latest_news()

    elif "clima" in comando or "temperatura" in comando:
        # Ejemplo: "clima en Guadalajara"
        if "en" in comando:
            ciudad = comando.split("en")[-1].strip()
            return get_weather_report(ciudad)
        else:
            hablar("¿De qué ciudad quieres saber el clima?")
            return None

    elif "wikipedia" in comando:
        consulta = comando.replace("buscar", "").replace("wikipedia", "").strip()
        return search_on_wikipedia(consulta)

    elif "buscar" in comando or "google" in comando:
        consulta = comando.replace("buscar", "").replace("google", "").strip()
        return search_on_google(consulta)

    return None