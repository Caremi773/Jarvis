import datetime

def obtener_hora_actual():
    return datetime.datetime.now().strftime('%H:%M:%S') # Obtener la hora actual

def obtener_saludo():
    hora = datetime.datetime.now().hour # Obtener la hora actual
    if hora < 12: # Si la hora es menor a 12
        return "Buenos días" # Retornar buenos días
    elif hora < 18: # Si la hora es menor a 18
        return "Buenas tardes" # Retornar buenas tardes
    else: # Si no es ninguna de las anteriores
        return "Buenas noches" # Retornar buenas noches