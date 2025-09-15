from random import choice
from core.usuario import obtener_usuario
from core.comandos import procesar_comando
from core.voz import escuchar_comando_corto, hablar, escuchar_comando
from core.asistente import obtener_saludo, obtener_hora_actual
from utils import ofrecer_ayuda, saludar
from threading import Thread
from aprendizaje_no_supervisado.whatsapp_aprendizaje import iniciar_whatsapp_driver, escuchar_y_aprender

# Lista de nombres válidos para invocar al asistente
nombres_validos = ["yarvis", "jarvis", "yervis", "iarvis"]
assistant_name = "yarvis"  # Nombre del asistente

try:
    nombre_usuario, usuario_id = obtener_usuario(assistant_name)
    if not usuario_id or not isinstance(usuario_id, int):
        raise ValueError("ID de usuario inválido")
except Exception as e:
    hablar("Hubo un error al obtener tu información. Intenta más tarde.")
    print(f"Error crítico al obtener usuario: {e}")
    exit()

# # Lanzar WhatsApp listener en segundo plano
# driver_whatsapp = iniciar_whatsapp_driver()
# thread_whatsapp = Thread(target=escuchar_y_aprender, args=(driver_whatsapp,), daemon=True).start()

saludo = choice(saludar)
hora_actual = obtener_hora_actual() # Obtener la hora actual

hablar(f"{saludo}, son las {hora_actual}. ¿En qué puedo ayudarte?") # Hablar el saludo y la hora actual

while True: # Bucle infinito para escuchar comandos
    comando = escuchar_comando_corto()

    if any(nombre in comando for nombre in nombres_validos):
        # Encontrar el nombre invocador y limpiar el comando
        for nombre in nombres_validos:
            if nombre in comando:
                comando = comando.replace(nombre, "").strip()
                break

        if comando:  # Si el comando no está vacío
            print(f"Modo activo: ejecutando comando -> {comando}")
            procesar_comando(comando, assistant_name, usuario_id, nombre_usuario)  # Procesar el comando
        else:
            hablar(choice(ofrecer_ayuda))
            comando = escuchar_comando_corto()
            procesar_comando(comando, assistant_name, usuario_id, nombre_usuario)  # Procesar el comando
    else:
        pass  # No mostrar nada para que no repita “no se detectó...”