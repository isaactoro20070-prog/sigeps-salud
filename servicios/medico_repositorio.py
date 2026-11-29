"""Repositorio de médicos: persistencia de la clase Medico en MySQL."""

from database.conexion import obtener_conexion
from modelos.medico import Medico


class MedicoRepositorio:
    """Patrón repositorio para Medico (tabla medicos)."""

    def guardar(self, medico: Medico) -> None:
        """Inserta un médico o actualiza sus datos si ya existe."""
        sql = (
            "INSERT INTO medicos VALUES (%s,%s,%s,%s,%s) "
            "ON DUPLICATE KEY UPDATE nombre=VALUES(nombre), email=VALUES(email), "
            "especialidad=VALUES(especialidad), registro_medico=VALUES(registro_medico)"
        )
        datos = (
            medico.get_id(),
            medico.get_nombre(),
            medico.get_email(),
            medico.get_especialidad(),
            medico.get_registro_medico(),
        )
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, datos)
            con.commit()

    def buscar_por_id(self, id_medico: str):
        """Devuelve el Medico con esa identificación o None."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM medicos WHERE id = %s", (id_medico,))
                fila = cur.fetchone()
        return Medico(*fila) if fila else None

    def listar_todos(self) -> list:
        """Devuelve todos los médicos ordenados por nombre."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM medicos ORDER BY nombre")
                return [Medico(*fila) for fila in cur.fetchall()]

    def eliminar(self, id_medico: str) -> bool:
        """Elimina un médico; sus programas quedan sin médico (ON DELETE SET NULL)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("DELETE FROM medicos WHERE id = %s", (id_medico,))
                eliminado = cur.rowcount > 0
            con.commit()
        return eliminado
