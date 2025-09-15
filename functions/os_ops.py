from dotenv import load_dotenv
import os

# Carga las variables del archivo .env
load_dotenv()
# Accede a las variables de entorno

paths = {
    'notepad': os.getenv("notepad"),
    'discord': os.getenv("discord"),
    'calculator': os.getenv("calculator"),
    'steam': os.getenv("steam"),
    "chrome": os.getenv("chrome"),
    "vscode": os.getenv("vscode"),
    "word": os.getenv("word"),
    "explorer": os.getenv("explorer")
}

# Diccionario de alias para detectar sinónimos de los nombres
alias_apps = {
    "notepad": ["notepad", "bloc de notas"],
    "discord": ["discord"],
    "calculator": ["calculadora", "calculator"],
    "steam": ["steam"],
    "chrome": ["chrome", "navegador", "google", "chrome navegador"],
    "vscode": ["vscode", "visual studio code", "code"],
    "word": ["word", "microsoft word", "documentos"],
    "explorer": ["explorer", "explorador de archivos", "explorador"]
}