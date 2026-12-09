import os
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv

# * =====================carga de configuraciones=================================
load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

config = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT")),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "use_pure": True
}
# * ==============================================================================


# * =======================conexion a la base de datos===========================
def conectar():
    """Abre y retorna la conexión con la base de datos MySQL."""
    return mysql.connector.connect(**config)
# * ==============================================================================
