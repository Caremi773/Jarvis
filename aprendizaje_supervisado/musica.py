import os
import time
import webbrowser
import pywhatkit
import pyautogui
from core.voz import hablar
from ytmusicapi import YTMusic

# Inicializar YTMusic
ytmusic = YTMusic()

def reproducir_en_youtube(cancion):
    pywhatkit.playonyt(cancion) # Reproducir en YouTube

def play_song(song_name):

    # Buscar la canción en YouTube Music
    results = ytmusic.search(query=song_name, filter='songs') # Buscar la canción
    if results:
        song_id = results[0]['videoId'] # Obtener el ID de la canción
        url = f"https://music.youtube.com/watch?v={song_id}" # Abrir la canción en YouTube Music
        webbrowser.open(url) # Abrir el navegador con la URL
    else:
        hablar("No encontré la canción en YouTube Music")

# def reproducir_actual():
#     global musica_en_reproduccion
#     if canciones:
#         pygame.mixer.music.load(canciones[indice_cancion_actual])
#         pygame.mixer.music.play()
#         nombre_cancion = os.path.basename(canciones[indice_cancion_actual])
#         hablar(f"Reproduciendo {nombre_cancion}")
#         musica_en_reproduccion = True
#     else:
#         hablar("No hay canciones para reproducir.")

def reproducir_playlist_youtube_music(url_playlist):
    """Abre una playlist directamente en YouTube Music."""
    webbrowser.open(url_playlist)

# def pausa():
#     global musica_en_reproduccion
#     if musica_en_reproduccion and pygame.mixer.music.get_busy():
#         pygame.mixer.music.pause()
#         hablar("Canción en pausa")
#         musica_en_reproduccion = False

# def reanudar():
#     global musica_en_reproduccion
#     if not musica_en_reproduccion:
#         pygame.mixer.music.unpause()
#         hablar("Reproducción reanudada")
#         musica_en_reproduccion = True

# def siguiente():
#     global indice_cancion_actual
#     if reproduciendo_local and indice_cancion_actual + 1 < len(canciones):
#         indice_cancion_actual += 1
#         reproducir_actual()
#     else:
#         hablar("No hay más canciones en la lista.")
