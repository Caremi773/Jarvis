# Memoria de chistes contados recientemente (máx 5)
from random import choice

from core.voz import hablar

from utils import chistes_por_tema


historial_chistes = []

# Función para contar chiste por tema (si se desea)
def contar_chiste(tema=None):
    global historial_chistes

    if tema and tema in chistes_por_tema:
        posibles_chistes = [chiste for chiste in chistes_por_tema[tema] if chiste not in historial_chistes]
    else:
        # Mezcla todos los temas si no se especifica
        todos = sum(chistes_por_tema.values(), [])
        posibles_chistes = [chiste for chiste in todos if chiste not in historial_chistes]

    if not posibles_chistes:
        historial_chistes = []  # Reinicia si ya contó todos
        return "Ya conté todos los chistes disponibles por ahora. ¡Inténtalo de nuevo en un momento!"

    chiste = choice(posibles_chistes)
    historial_chistes.append(chiste)
    if len(historial_chistes) > 5:
        historial_chistes.pop(0)

    hablar(chiste)
    return chiste