import os
import mysql.connector


def conectar():
    """Abre uma conexão com o banco MySQL do TourWise."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", ""),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "TourWise"),
        connection_timeout=15,
    )
