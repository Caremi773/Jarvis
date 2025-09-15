import openai
import json
from pynput import keyboard
import wave
import sounddevice as sd
import time
import os
import subprocess
import datetime as dt

client = openai.OpenAI()

def setup_asistente(cliente, assistant_name):
    # This function creates a new assistant with the OpenAI Assistant API.
    asistente = cliente.beta.assistants.create( # Crea un asistente
        name=assistant_name, # Nombre del asistente
        instructions= f""" 
            Eres un amigo. Tu nombre es {assistant_name} . Estás manteniendo una 
            conversación oral con un usuario. Nunca mostrarás 
            texto en formato Markdown ni de ningún tipo, y hablarás de 
            forma concisa y conversacional. Adoptarás cualquier personaje que el usuario 
            te pida. 
            """ , model ="gpt-4-1106-preview",
    ) # se pasan las instrucciones al asistente y se le asigna el modelo
    # Create a thread
    thread = client.beta.threads.create() # Crea un hilo
    return asistente.id, thread.id # Devuelve el id del asistente y el id del hilo