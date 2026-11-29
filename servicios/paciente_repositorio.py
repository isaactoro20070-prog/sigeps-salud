"""Repositorio de pacientes: única clase que conoce el SQL de la tabla pacientes."""

from database.conexion import consultar, ejecutar_sentencia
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
        ejecutar_sentencia(sql, datos)

    def buscar_por_id(self, id_paciente: str):
        """Devuelve el Paciente con esa identificación o None."""
        filas = consultar("SELECT * FROM pacientes WHERE id = %s", (id_paciente,))
        return Paciente(*filas[0]) if filas else None

    def listar_todos(self) -> list:
        """Devuelve todos los pacientes ordenados por nombre."""
        filas = consultar("SELECT * FROM pacientes ORDER BY nombre")
        return [Paciente(*fila) for fila in filas]

    def actualizar_promedio(self, id_paciente: str, promedio: float) -> None:
        """Actualiza el puntaje promedio de evolución del paciente."""
        sql = "UPDATE pacientes SET puntaje_promedio = %s WHERE id = %s"
        ejecutar_sentencia(sql, (promedio, id_paciente))

    def eliminar(self, id_paciente: str) -> bool:
        """Elimina el paciente y sus inscripciones; devuelve True si existía."""
        ejecutar_sentencia(
            "DELETE FROM inscripciones WHERE paciente_id = %s", (id_paciente,)
        )
        filas, _ = ejecutar_sentencia(
            "DELETE FROM pacientes WHERE id = %s", (id_paciente,)
        )
        return filas > 0
