"""Repositorio de médicos: persistencia de la clase Medico en MySQL."""

from database.conexion import consultar, ejecutar_sentencia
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
        ejecutar_sentencia(sql, datos)

    def buscar_por_id(self, id_medico: str):
        """Devuelve el Medico con esa identificación o None."""
        filas = consultar("SELECT * FROM medicos WHERE id = %s", (id_medico,))
        return Medico(*filas[0]) if filas else None

    def listar_todos(self) -> list:
        """Devuelve todos los médicos ordenados por nombre."""
        filas = consultar("SELECT * FROM medicos ORDER BY nombre")
        return [Medico(*fila) for fila in filas]

    def eliminar(self, id_medico: str) -> bool:
        """Elimina un médico; sus programas quedan sin médico (ON DELETE SET NULL)."""
        filas, _ = ejecutar_sentencia("DELETE FROM medicos WHERE id = %s", (id_medico,))
        return filas > 0
