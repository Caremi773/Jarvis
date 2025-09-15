from random import choice
from aprendizaje_no_supervisado import comandos_ans
from core.voz import hablar
from database.consultas import almacenar_conversacion, almacenar_aprendizaje
from aprendizaje_supervisado import comandos_as
from functions import comandos_apps
from utils import abrir_texto

def procesar_comando(comando, assistant_name, usuario_id, nombre_usuario):
    # Ya se validó el nombre en main.py, así que no lo revisamos otra vez
    if not comando:
        return
    
    hablar(choice(abrir_texto))  # Respuesta aleatoria al abrir una aplicación

    # Guardar la conversación
    almacenar_conversacion(usuario_id, comando, "voz")
    
    respuesta = comandos_ans.comandos_no_supervisado(comando, nombre_usuario, usuario_id)

    if not respuesta:
        respuesta = comandos_apps.comandos(comando, nombre_usuario)
    
    if not respuesta:
        respuesta = comandos_as.comandos(comando, nombre_usuario)
        almacenar_aprendizaje("supervisado", comando, respuesta)

    
    almacenar_conversacion(usuario_id, respuesta, "voz") # Almacenar la conversación en la base de datos
    almacenar_aprendizaje("supervisado", comando, respuesta) # Almacenar el aprendizaje en la base de datos
