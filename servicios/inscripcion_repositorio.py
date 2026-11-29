"""Repositorio de inscripciones y sus valoraciones (tablas inscripciones y valoraciones)."""

from database.conexion import obtener_conexion
from modelos.inscripcion import Inscripcion
from modelos.valoracion import Valoracion


class InscripcionRepositorio:
    """Patrón repositorio para Inscripcion (equivale a MatriculaRepositorio)."""

    def guardar(self, inscripcion: Inscripcion) -> None:
        """Inserta la inscripción y le asigna el id generado por MySQL."""
        sql = "INSERT INTO inscripciones (paciente_id, programa_codigo) VALUES (%s,%s)"
        datos = (
            inscripcion.get_paciente().get_id(),
            inscripcion.get_programa().get_codigo(),
        )
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, datos)
                inscripcion.set_id(cur.lastrowid)
            con.commit()

    def guardar_valoracion(
        self, inscripcion: Inscripcion, valoracion: Valoracion
    ) -> None:
        """Guarda una valoración que pertenece a la inscripción."""
        sql = "INSERT INTO valoraciones (inscripcion_id, actividad, puntaje) VALUES (%s,%s,%s)"
        datos = (
            inscripcion.get_id(),
            valoracion.get_actividad(),
            valoracion.get_puntaje(),
        )
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, datos)
            con.commit()

    def listar_todos(self, pacientes: dict, programas: dict) -> list:
        """Reconstruye todas las inscripciones con sus valoraciones.

        'pacientes' y 'programas' son diccionarios {clave: objeto} ya cargados.
        """
        inscripciones = {}
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(
                    "SELECT id, paciente_id, programa_codigo FROM inscripciones"
                )
                for id_ins, id_pac, codigo in cur.fetchall():
                    if id_pac in pacientes and codigo in programas:
                        inscripciones[id_ins] = Inscripcion(
                            pacientes[id_pac], programas[codigo], id_ins
                        )
                cur.execute(
                    "SELECT inscripcion_id, actividad, puntaje FROM valoraciones ORDER BY id"
                )
                for id_ins, actividad, puntaje in cur.fetchall():
                    if id_ins in inscripciones:
                        inscripciones[id_ins].agregar_valoracion(
                            actividad, float(puntaje)
                        )
        return list(inscripciones.values())

    def eliminar(self, id_inscripcion: int) -> bool:
        """Elimina la inscripción; MySQL borra sus valoraciones (ON DELETE CASCADE)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(
                    "DELETE FROM inscripciones WHERE id = %s", (id_inscripcion,)
                )
                eliminado = cur.rowcount > 0
            con.commit()
        return eliminado
