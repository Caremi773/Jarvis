from aprendizaje_no_supervisado.modelo import aprender

def aprender_de_google(consulta, respuesta):
    # Se puede limpiar o resumir mejor, pero guardamos tal cual por ahora
    aprender(consulta.lower(), respuesta)