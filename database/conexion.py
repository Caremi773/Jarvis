import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv
import os

# Carga las variables del archivo .env
load_dotenv()

# Acceso a las variables de entorno
# Accede a las variables
DB_NAME = os.getenv("DBNAME")
DB_USER = os.getenv("USER")
DB_PASSWORD = os.getenv("PASSWORD")
DB_HOST = os.getenv("HOST")
DB_PORT = os.getenv("PORT")


# Configura los parámetros de conexión
def conectar_bd():
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
            options='-c client_encoding=UTF8'
        )
        return conn
    except Exception as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None