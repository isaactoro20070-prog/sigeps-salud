"""Servicio GestorProgramas: administra programas de salud e inscripciones."""

from modelos.inscripcion import Inscripcion
from modelos.programa_salud import ProgramaSalud


class GestorProgramas:
    """Administra programas e inscripciones (equivale a GestorCursos).

    Mantiene una asociación con los programas (1 gestor -> * programas) y
    registra las inscripciones que conectan pacientes con programas.
    """

    def __init__(self):
        self.__programas = []
        self.__inscripciones = []

    # ----- Programas -----
    def registrar_programa(self, programa: ProgramaSalud) -> None:
        """Agrega un programa validando que el código no se repita."""
        if not isinstance(programa, ProgramaSalud):
            raise TypeError("Solo se pueden registrar objetos ProgramaSalud.")
        if self.buscar_programa(programa.get_codigo()) is not None:
            raise ValueError(f"Ya existe el programa {programa.get_codigo()}.")
        self.__programas.append(programa)

    def buscar_programa(self, codigo: str):
        """Busca un programa por código; devuelve None si no existe."""
        codigo = str(codigo).strip().upper()
        for programa in self.__programas:
            if programa.get_codigo() == codigo:
                return programa
        return None

    def listar_programas(self) -> list:
        """Devuelve una copia de la lista de programas."""
        return list(self.__programas)

    # ----- Inscripciones -----
    def cupos_disponibles(self, programa: ProgramaSalud) -> int:
        """Calcula los cupos libres de un programa."""
        ocupados = len(self.inscripciones_de_programa(programa.get_codigo()))
        return programa.get_cupo_maximo() - ocupados

    def inscribir(self, paciente, programa: ProgramaSalud) -> Inscripcion:
        """Inscribe un paciente validando cupo y que no esté repetido."""
        if self.buscar_inscripcion(paciente.get_id(), programa.get_codigo()):
            raise ValueError("El paciente ya está inscrito en este programa.")
        if self.cupos_disponibles(programa) <= 0:
            raise ValueError(f"El programa {programa.get_nombre()} no tiene cupos.")
        inscripcion = Inscripcion(paciente, programa)
        self.__inscripciones.append(inscripcion)
        return inscripcion

    def agregar_inscripcion(self, inscripcion: Inscripcion) -> None:
        """Agrega una inscripción ya existente (por ejemplo, cargada de la BD)."""
        self.__inscripciones.append(inscripcion)

    def buscar_inscripcion(self, id_paciente: str, codigo: str):
        """Busca la inscripción de un paciente en un programa."""
        for inscripcion in self.inscripciones_de_programa(codigo):
            if inscripcion.get_paciente().get_id() == str(id_paciente).strip():
                return inscripcion
        return None

    def inscripciones_de_programa(self, codigo: str) -> list:
        """Lista las inscripciones de un programa."""
        codigo = str(codigo).strip().upper()
        return [
            i for i in self.__inscripciones if i.get_programa().get_codigo() == codigo
        ]

    def inscripciones_de_paciente(self, id_paciente: str) -> list:
        """Lista las inscripciones de un paciente."""
        id_paciente = str(id_paciente).strip()
        return [
            i for i in self.__inscripciones if i.get_paciente().get_id() == id_paciente
        ]

    def eliminar_inscripciones_de_paciente(self, id_paciente: str) -> None:
        """Elimina en memoria las inscripciones de un paciente retirado."""
        for inscripcion in self.inscripciones_de_paciente(id_paciente):
            self.__inscripciones.remove(inscripcion)

    def promedio_paciente(self, id_paciente: str) -> float:
        """Promedio general de evolución del paciente en todos sus programas."""
        promedios = [
            i.promedio()
            for i in self.inscripciones_de_paciente(id_paciente)
            if i.get_valoraciones()
        ]
        return round(sum(promedios) / len(promedios), 2) if promedios else 0.0
