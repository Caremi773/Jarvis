from random import choice
from aprendizaje_no_supervisado.chistes import contar_chiste
from core.voz import escuchar_comando, hablar
from aprendizaje_no_supervisado.navegador_aprendizaje import aprender_de_google
from aprendizaje_no_supervisado.modelo import responder
from aprendizaje_no_supervisado.neuronas.help import razonamiento_math, problemas_cargados
from aprendizaje_no_supervisado.neuronas.problemas_ml import NeuronaProblemasNoSupervisado
from utils import resolver_problemas_matematicos

historial_chistes = []

def comandos_no_supervisado(comando, nombre_usuario, usuario_id):
    # # Intentar aprender del navegador si es una consulta de búsqueda
    # if any(palabra in comando for palabra in ["buscar", "quién es", "qué es"]):
    #     respuesta = aprender_de_google(comando)
    #     if respuesta:
    #         hablar(respuesta)
    #         return respuesta

    if "chiste" in comando:
        if "animal" in comando:
            return contar_chiste("animales")
        elif "escuela" in comando or "colegio" in comando:
            return contar_chiste("escuela")
        elif "familia" in comando:
            return contar_chiste("familia")
        else:
            return contar_chiste()  # Aleatorio de cualquier tema
        
    if "problema matemático" in comando or "resolver problema" in comando or "resuelve el siguiente" in comando:
        hablar(choice(resolver_problemas_matematicos))  # Hablar una frase de inicio
        comando = escuchar_comando()  # Escuchar el comando para obtener el problema matemático
        if any(palabra in comando for palabra in razonamiento_math):  # Si el comando contiene razonamiento matemático
            for palabra in razonamiento_math:
                if palabra in comando:
                    comando = comando.replace(palabra, "").strip()
            respuesta_comando = NeuronaProblemasNoSupervisado()

            neurona = NeuronaProblemasNoSupervisado()

            # Aprender todos los problemas cargados desde help.py
            for problema in problemas_cargados:
                neurona.agregar_problema(problema["texto"], problema["solucion"])

            # Resolver el problema dado
            respuesta = neurona.resolver_problema(respuesta_comando)
            return respuesta

    # Intentar aprender de conversaciones de WhatsApp
    respuesta = responder(comando)
    if respuesta:
        hablar(respuesta)
        return respuesta

    return None  # Si no se aprendió nada, se devuelve None