from .conexion import conectar_bd

def insertar_usuario(nombre, whatsapp_id):
    """
    Inserta un nuevo usuario en la base de datos.
    :param nombre: Nombre del usuario.
    :param whatsapp_id: ID de WhatsApp del usuario.
    """
    conn = conectar_bd() # Conectar a la base de datos
    if conn: # Verificar si la conexión fue exitosa
        cursor = conn.cursor() # Crear un cursor para ejecutar consultas
        
        try: 
            # Evita duplicados por nombre
            cursor.execute("SELECT id FROM usuarios WHERE nombre = %s", (nombre,))
            existente = cursor.fetchone()
            if existente:
                return existente[0]  # Ya existe

            # Insertar nuevo usuario
            cursor.execute(
                "INSERT INTO usuarios (nombre, whatsapp_id) VALUES (%s, %s) RETURNING id",
                (nombre, whatsapp_id)
            )
            usuario_id = cursor.fetchone()[0]
            conn.commit()
            return usuario_id
        except Exception as e:
            print(f"Error al insertar el usuario: {e}")
            return None  # <- Agrega esto para evitar que regrese None implícito
        finally:
            cursor.close() # Cerrar el cursor
            conn.close() # Cerrar la conexión
    else:
        print("No se pudo conectar a la base de datos")
        return None
    

def obtener_o_crear_usuario_por_numero(numero):
    conn = conectar_bd()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT id FROM usuarios WHERE whatsapp_id = %s", (numero,))
        resultado = cursor.fetchone()

        if resultado:
            return resultado[0]
        else:
            return insertar_usuario(nombre=numero, whatsapp_id=numero)
    except Exception as e:
        print(f"Error al obtener o crear usuario: {e}")
        return None
    finally:
        cursor.close()
        conn.close()

def insertar_conversacion(usuario_id, mensaje, fuente, emisor):
    conn = conectar_bd()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO conversaciones (usuario_id, mensaje, fuente, emisor) VALUES (%s, %s, %s, %s)",
                (usuario_id, mensaje, fuente, emisor)
            )
            conn.commit()
        except Exception as e:
            print(f"Error al insertar conversación: {e}")
        finally:
            cursor.close()
            conn.close()


def almacenar_conversacion(usuario_id, mensaje, fuente):
    conn = conectar_bd() # Conectar a la base de datos
    if conn: # Verificar si la conexión fue exitosa
        cursor = conn.cursor() # Crear un cursor para ejecutar consultas
        try:
            cursor.execute( # Ejecutar la consulta de inserción
                "INSERT INTO conversaciones (usuario_id, mensaje, fuente) VALUES (%s, %s, %s)", # Consulta SQL
                (usuario_id, mensaje, fuente)
            )
            conn.commit() # Confirmar la transacción
        except Exception as e:
            print(f"Error al almacenar la conversación: {e}")
        finally:
            cursor.close() # Cerrar el cursor
            conn.close() # Cerrar la conexión

def almacenar_aprendizaje(tipo, entrada, salida):
    conn = conectar_bd() # Conectar a la base de datos
    if conn: # Verificar si la conexión fue exitosa
        cursor = conn.cursor() # Crear un cursor para ejecutar consultas
        try:
            cursor.execute( # Ejecutar la consulta de inserción
                "INSERT INTO aprendizajes (tipo, entrada, salida) VALUES (%s, %s, %s)", # Consulta SQL
                (tipo, entrada, salida)
            )
            conn.commit() # Confirmar la transacción
        except Exception as e:
            print(f"Error al almacenar el aprendizaje: {e}")
        finally:
            cursor.close() # Cerrar el cursor
            conn.close() # Cerrar la conexión