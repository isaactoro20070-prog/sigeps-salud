"""Repositorio de programas de salud (tabla programas)."""

from database.conexion import obtener_conexion
from modelos.programa_salud import ProgramaSalud


class ProgramaRepositorio:
    """Patrón repositorio para ProgramaSalud (equivale a CursoRepositorio)."""

    def guardar(self, programa: ProgramaSalud) -> None:
        """Inserta un programa o actualiza sus datos si ya existe."""
        medico = programa.get_medico()
        sql = (
            "INSERT INTO programas VALUES (%s,%s,%s,%s,%s) "
            "ON DUPLICATE KEY UPDATE nombre=VALUES(nombre), sesiones=VALUES(sesiones), "
            "cupo_maximo=VALUES(cupo_maximo), medico_id=VALUES(medico_id)"
        )
        datos = (
            programa.get_codigo(),
            programa.get_nombre(),
            programa.get_sesiones(),
            programa.get_cupo_maximo(),
            medico.get_id() if medico else None,
        )
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, datos)
            con.commit()

    def buscar_por_id(self, codigo: str, medicos: dict | None = None):
        """Devuelve el programa con ese código (y su médico si se conoce)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM programas WHERE codigo = %s", (codigo,))
                fila = cur.fetchone()
        return self.__construir(fila, medicos or {}) if fila else None

    def listar_todos(self, medicos: dict | None = None) -> list:
        """Devuelve todos los programas reconstruyendo la asociación con el médico.

        'medicos' es un diccionario {id_medico: Medico} ya cargado.
        """
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM programas ORDER BY codigo")
                filas = cur.fetchall()
        return [self.__construir(fila, medicos or {}) for fila in filas]

    def eliminar(self, codigo: str) -> bool:
        """Elimina un programa y sus inscripciones; devuelve True si existía."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(
                    "DELETE FROM inscripciones WHERE programa_codigo = %s", (codigo,)
                )
                cur.execute("DELETE FROM programas WHERE codigo = %s", (codigo,))
                eliminado = cur.rowcount > 0
            con.commit()
        return eliminado

    @staticmethod
    def __construir(fila: tuple, medicos: dict) -> ProgramaSalud:
        """Convierte una fila de la tabla en un objeto ProgramaSalud."""
        codigo, nombre, sesiones, cupo, medico_id = fila
        programa = ProgramaSalud(codigo, nombre, sesiones, cupo)
        if medico_id in medicos:
            programa.asignar_medico(medicos[medico_id])
        return programa
