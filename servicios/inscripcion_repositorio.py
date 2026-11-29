"""Repositorio de inscripciones y sus valoraciones (tablas inscripciones y valoraciones)."""

from database.conexion import consultar, ejecutar_sentencia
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
        _, nuevo_id = ejecutar_sentencia(sql, datos)
        inscripcion.set_id(nuevo_id)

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
        ejecutar_sentencia(sql, datos)

    def listar_todos(self, pacientes: dict, programas: dict) -> list:
        """Reconstruye todas las inscripciones con sus valoraciones.

        Los parámetros son diccionarios {clave: objeto} ya cargados.
        """
        inscripciones = {}
        filas = consultar("SELECT id, paciente_id, programa_codigo FROM inscripciones")
        for id_ins, id_pac, codigo in filas:
            if id_pac in pacientes and codigo in programas:
                inscripciones[id_ins] = Inscripcion(
                    pacientes[id_pac], programas[codigo], id_ins
                )
        filas = consultar(
            "SELECT inscripcion_id, actividad, puntaje FROM valoraciones ORDER BY id"
        )
        for id_ins, actividad, puntaje in filas:
            if id_ins in inscripciones:
                inscripciones[id_ins].agregar_valoracion(actividad, float(puntaje))
        return list(inscripciones.values())

    def eliminar(self, id_inscripcion: int) -> bool:
        """Elimina la inscripción; MySQL borra sus valoraciones (ON DELETE CASCADE)."""
        filas, _ = ejecutar_sentencia(
            "DELETE FROM inscripciones WHERE id = %s", (id_inscripcion,)
        )
        return filas > 0
