import difflib
from utils import contactos_whatsapp

conocimiento = {}

def aprender(clave, respuesta):
    conocimiento[clave] = respuesta

def responder(clave):
    for k in conocimiento:
        if k in clave:
            return conocimiento[k]
    return None

def extraer_destinatario(comando, contactos_whatsapp):
    """
    Busca un nombre de contacto dentro del comando.
    Devuelve el nombre del contacto si lo encuentra, de lo contrario None.
    """
    comando = comando.lower()
    for nombre in contactos_whatsapp:
        if nombre.lower() in comando:
            return nombre
    return None


def buscar_numero(texto):
    texto = texto.lower()

    # 1. Coincidencia exacta
    for nombre in contactos_whatsapp:
        if nombre in texto:
            return contactos_whatsapp[nombre], nombre

    # 2. Coincidencia aproximada (usa difflib)
    posibles_nombres = list(contactos_whatsapp.keys())
    coincidencias = difflib.get_close_matches(texto, posibles_nombres, n=1, cutoff=0.7)
    if coincidencias:
        nombre_encontrado = coincidencias[0]
        return contactos_whatsapp[nombre_encontrado], nombre_encontrado

    return None, None