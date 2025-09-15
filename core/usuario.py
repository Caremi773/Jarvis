import json
import os
from core.voz import escuchar_comando_corto, hablar, escuchar_comando
from database.consultas import insertar_usuario

# almacenamos el nombre del usuario
archivo_usuario = "usuario.json"

def obtener_datos_guardados():
    if os.path.exists(archivo_usuario): # Verificamos si el archivo existe
        try:
            with open(archivo_usuario, "r", encoding="utf-8") as file: # Abrimos el archivo en modo lectura
                datos = json.load(file) # Cargamos el contenido del archivo JSON
                if "nombre" in datos and "usuario_id" in datos: # Verificamos si las claves existen
                    return datos["nombre"], datos["usuario_id"] # Retornamos el nombre y el ID del usuario
        except (json.JSONDecodeError, UnicodeDecodeError) as e: # Si hay un error al decodificar el JSON o leer el archivo, lo ignoramos
            print(f"[obtener_datos_guardados] Archivo corrupto o mal codificado: {e}")
            try:
                os.remove(archivo_usuario)  # Eliminamos el archivo dañado
                print("[obtener_datos_guardados] Archivo usuario.json eliminado por corrupción.")
            except Exception as err:
                print(f"[obtener_datos_guardados] No se pudo eliminar el archivo dañado: {err}")
    return None, None

def guardar_datos(nombre, usuario_id):
    datos = {"nombre": nombre, "usuario_id": usuario_id} # Creamos un diccionario con el nombre y el ID del usuario
    try:
        with open(archivo_usuario, "w", encoding="utf-8") as file:
            json.dump(datos, file)  # Guardamos el nombre y el ID del usuario
    except Exception as e:
        print(f"[guardar_datos] Error al guardar el archivo: {e}")


def pedir_nombre(assistant_name):
    hablar(f"Hola, soy {assistant_name} ¿Cuál es tu nombre?")
    nombre = escuchar_comando_corto() # Escuchar el nombre del usuario

    hablar("¿Cuál es tu número o ID de WhatsApp?")
    whatsapp_id = escuchar_comando_corto()

    if  nombre:
        nombre = nombre.lower()
        try:
            usuario_id = insertar_usuario(nombre, whatsapp_id)
            if usuario_id is None:
                raise ValueError("Error: No se pudo insertar el usuario en la base de datos.")

            guardar_datos(nombre, usuario_id)
            return nombre, usuario_id
        
        except Exception as e:
            print(f"[pedir_nombre] Error al insertar usuario: {e}")
            hablar("Ocurrió un error al guardar tus datos. Intenta más tarde.")
            return None, None
    else:
        hablar("Lo siento, no entendí lo que dijiste. ¿Podrías repetirlo?")
        return pedir_nombre(assistant_name)

def obtener_usuario(assistant_name):
    nombre, usuario_id = obtener_datos_guardados() # Obtener el nombre del usuario
    if nombre and usuario_id:
        return nombre, usuario_id
    else:
        nombre, usuario_id = pedir_nombre(assistant_name)
        if nombre and usuario_id:
            return nombre, usuario_id
        else:
            raise Exception("No se pudo obtener ni registrar al usuario.")