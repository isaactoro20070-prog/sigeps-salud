"""Repositorio de pacientes: única clase que conoce el SQL de la tabla pacientes."""

from database.conexion import obtener_conexion
from modelos.paciente import Paciente


class PacienteRepositorio:
    """Patrón repositorio para Paciente (equivale a EstudianteRepositorio).

    La clase de dominio Paciente no sabe nada de SQL; esta clase se encarga
    de guardar, buscar, listar y eliminar pacientes en MySQL.
    """

    def guardar(self, paciente: Paciente) -> None:
        """Inserta un paciente o actualiza sus datos si ya existe."""
        sql = (
            "INSERT INTO pacientes VALUES (%s,%s,%s,%s,%s,%s) "
            "ON DUPLICATE KEY UPDATE nombre=VALUES(nombre), email=VALUES(email), "
            "eps=VALUES(eps), puntaje_promedio=VALUES(puntaje_promedio)"
        )
        datos = (
            paciente.get_id(),
            paciente.get_nombre(),
            paciente.get_email(),
            paciente.get_historia_clinica(),
            paciente.get_eps(),
            paciente.get_puntaje_promedio(),
        )
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, datos)
            con.commit()

    def buscar_por_id(self, id_paciente: str):
        """Devuelve el Paciente con esa identificación o None."""
        sql = "SELECT * FROM pacientes WHERE id = %s"
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, (id_paciente,))
                fila = cur.fetchone()
        return Paciente(*fila) if fila else None

    def listar_todos(self) -> list:
        """Devuelve todos los pacientes ordenados por nombre."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM pacientes ORDER BY nombre")
                return [Paciente(*fila) for fila in cur.fetchall()]

    def actualizar_promedio(self, id_paciente: str, promedio: float) -> None:
        """Actualiza el puntaje promedio de evolución del paciente."""
        sql = "UPDATE pacientes SET puntaje_promedio = %s WHERE id = %s"
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, (promedio, id_paciente))
            con.commit()

    def eliminar(self, id_paciente: str) -> bool:
        """Elimina el paciente y sus inscripciones; devuelve True si existía."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(
                    "DELETE FROM inscripciones WHERE paciente_id = %s", (id_paciente,)
                )
                cur.execute("DELETE FROM pacientes WHERE id = %s", (id_paciente,))
                eliminado = cur.rowcount > 0
            con.commit()
        return eliminado
