import requests
import wikipedia
import pywhatkit as kit
from email.message import EmailMessage
import smtplib
from decouple import config
from core.voz import hablar

def find_my_ip():
    ip_address = requests.get('https://api64.ipify.org?format=json').json()
    ip = ip_address["ip"]
    hablar(f"Tu dirección IP es {ip}")
    return ip

def search_on_wikipedia(query):
    try:
        results = wikipedia.summary(query, sentences=2)
        hablar(results)
        return results
    except wikipedia.exceptions.DisambiguationError as e:
        hablar("Tu búsqueda es ambigua, por favor sé más específico.")
        return str(e)
    except Exception:
        hablar("Lo siento, no encontré información en Wikipedia.")
        return None

def search_on_google(query):
    hablar(f"Buscando {query} en Google.")
    kit.search(query)
    return f"Búsqueda realizada: {query}"

NEWS_API_KEY = config("NEWS_API_KEY")

def get_latest_news():
    try:
        news_headlines = []
        res = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}&category=general").json()
        articles = res["articles"]
        for article in articles:
            respuesta = news_headlines.append(article["title"])
            hablar(respuesta)
        return news_headlines[:5]
    except Exception:
        hablar("No pude obtener las noticias en este momento.")
        return []

OPENWEATHER_APP_ID = config("OPENWEATHER_APP_ID")

def get_weather_report(city):
    try:
        res = requests.get(
            f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_APP_ID}&units=metric").json()
        weather = res["weather"][0]["main"]
        temperature = res["main"]["temp"]
        feels_like = res["main"]["feels_like"]
        mensaje = f"En {city} está {weather}. La temperatura es de {temperature} grados, pero se siente como {feels_like}."
        hablar(mensaje)
        return weather, f"{temperature}℃", f"{feels_like}℃"
    except Exception:
        hablar("No pude obtener el clima para esa ciudad.")
        return None
