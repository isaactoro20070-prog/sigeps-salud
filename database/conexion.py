"""Conexión centralizada a MySQL para el sistema SIGEPS."""

import os

import mysql.connector
from mysql.connector import Error

try:  # credenciales locales (archivo ignorado por Git)
    from database.config_bd import CONFIG_BD
except ImportError:  # si no existe, se usan variables de entorno
    CONFIG_BD = {
        "host": os.getenv("SIGEPS_DB_HOST", "localhost"),
        "user": os.getenv("SIGEPS_DB_USER", "root"),
        "password": os.getenv("SIGEPS_DB_PASSWORD", ""),
        "database": os.getenv("SIGEPS_DB_NAME", "sigeps_salud"),
        "charset": "utf8mb4",
    }


def obtener_conexion():
    """Abre y devuelve una conexión a la base de datos sigeps_salud.

    Lanza ConnectionError con un mensaje claro si MySQL no responde.
    """
    try:
        return mysql.connector.connect(**CONFIG_BD)
    except Error as error:
        raise ConnectionError(f"No se pudo conectar a MySQL: {error}") from error


def ejecutar_sentencia(sql: str, datos: tuple = ()) -> tuple:
    """Ejecuta INSERT, UPDATE o DELETE y confirma los cambios.

    Devuelve (filas_afectadas, ultimo_id_generado). Centraliza el bloque
    conexión-cursor-commit que antes se repetía en cada repositorio.
    """
    with obtener_conexion() as con:
        with con.cursor() as cur:
            cur.execute(sql, datos)
            resultado = (cur.rowcount, cur.lastrowid)
        con.commit()
    return resultado


def consultar(sql: str, datos: tuple = ()) -> list:
    """Ejecuta un SELECT y devuelve todas las filas como lista de tuplas."""
    with obtener_conexion() as con:
        with con.cursor() as cur:
            cur.execute(sql, datos)
            return cur.fetchall()
