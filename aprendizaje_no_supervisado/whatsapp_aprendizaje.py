from asyncio import wait
import pywhatkit
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from aprendizaje_no_supervisado.modelo import aprender
from core.voz import hablar
from database.conexion import conectar_bd
from database.consultas import insertar_conversacion, obtener_o_crear_usuario_por_numero
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def iniciar_whatsapp_driver():
    print("Iniciando navegador y escuchando WhatsApp Web...")

    driver = webdriver.Chrome()  # Asegúrate de tener el chromedriver en PATH
    driver.get("https://web.whatsapp.com") # Abre WhatsApp Web

    time.sleep(15)  # Tiempo para escanear el código QR (puedes mejorar esto)

    return driver

def insertar_ejemplo_supervisado(contexto, destinatario, mensaje):
    try:
        conn = conectar_bd()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO ejemplos_supervisados (contexto, destinatario, mensaje)
            VALUES (%s, %s, %s)
        """, (contexto, destinatario, mensaje))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print("Error al insertar ejemplo supervisado:", e)

def escuchar_y_aprender(driver):
    mensajes_previos = set()
    wait = WebDriverWait(driver, 10)
    print("Escuchando mensajes para aprendizaje...")

    while True:
        try:
            mensajes = driver.find_elements(By.CSS_SELECTOR, "div.message-in, div.message-out")

            for mensaje in mensajes[-10:]:
                try:
                    texto_element = mensaje.find_element(By.CSS_SELECTOR, "span.selectable-text")
                    texto = texto_element.text.strip()

                    clase = mensaje.get_attribute("class")
                    emisor = "usuario" if "message-in" in clase else "asistente"

                    contacto_element = wait.until(EC.presence_of_element_located((By.XPATH, "//header//span[@title]")))
                    numero = contacto_element.get_attribute("title")

                    if (numero, texto) in mensajes_previos:
                        continue

                    mensajes_previos.add((numero, texto))

                    usuario_id = obtener_o_crear_usuario_por_numero(numero)
                    insertar_conversacion(usuario_id, texto, "whatsapp")

                    index = mensajes.index(mensaje)
                    if emisor == "usuario" and index + 1 < len(mensajes):
                        siguiente = mensajes[index + 1]
                        clase_siguiente = siguiente.get_attribute("class")
                        if "message-out" in clase_siguiente:
                            respuesta_element = siguiente.find_element(By.CSS_SELECTOR, "span.selectable-text")
                            respuesta_texto = respuesta_element.text.strip()
                            aprender(texto.lower(), respuesta_texto)
                            # Guarda también en DB
                            insertar_ejemplo_supervisado(
                                contexto=texto.lower(),
                                destinatario="asistente",
                                mensaje=respuesta_texto
                            )
                except:
                    continue

            time.sleep(5)
        except KeyboardInterrupt:
            print("Aprendizaje detenido. Cerrando navegador.")
            driver.quit()
            break

def enviar_mensaje_whatsapp(numero, mensaje):
    try:
        print(f"Enviando mensaje a {numero}...")
        pywhatkit.sendwhatmsg_instantly(
            phone_no=numero,
            message=mensaje,
            wait_time=15,  # segundos que espera antes de enviar tras abrir la pestaña
            tab_close=True,  # cerrar pestaña después de enviar
            close_time=3     # segundos después del envío para cerrar
        )
        hablar("Mensaje enviado señor.")
    except Exception as e:
        print("Error al enviar mensaje:", e)
        hablar("Hubo un error al enviar el mensaje señor.")