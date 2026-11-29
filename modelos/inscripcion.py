"""Clase Inscripcion: vincula un Paciente con un ProgramaSalud."""

from modelos.valoracion import Valoracion


class Inscripcion:
    """Inscripción de un paciente en un programa (equivale a Matricula).

    Resuelve la relación muchos a muchos entre Paciente y ProgramaSalud.
    Las valoraciones se crean DENTRO de la inscripción (COMPOSICIÓN):
    nacen y mueren con ella; desde fuera solo se obtiene una copia.
    """

    def __init__(self, paciente, programa, id_inscripcion=None):
        self.__id = id_inscripcion
        self.__paciente = paciente
        self.__programa = programa
        self.__valoraciones = []  # composición: nacen y mueren con la inscripción

    def get_id(self):
        """Devuelve el id asignado por la base de datos (o None)."""
        return self.__id

    def set_id(self, id_inscripcion: int) -> None:
        """Asigna el id generado por la base de datos."""
        if int(id_inscripcion) <= 0:
            raise ValueError("El id de la inscripción debe ser positivo.")
        self.__id = int(id_inscripcion)

    def get_paciente(self):
        """Devuelve el paciente inscrito."""
        return self.__paciente

    def get_programa(self):
        """Devuelve el programa de salud."""
        return self.__programa

    def agregar_valoracion(self, actividad: str, puntaje: float) -> Valoracion:
        """Crea una Valoracion y la guarda dentro de la inscripción."""
        valoracion = Valoracion(actividad, puntaje)
        self.__valoraciones.append(valoracion)
        return valoracion

    def get_valoraciones(self) -> list:
        """Devuelve una copia de la lista de valoraciones."""
        return list(self.__valoraciones)

    def promedio(self) -> float:
        """Calcula el promedio de los puntajes (0.0 si no hay valoraciones)."""
        if not self.__valoraciones:
            return 0.0
        total = sum(v.get_puntaje() for v in self.__valoraciones)
        return round(total / len(self.__valoraciones), 2)

    def mostrar_info(self) -> str:
        """Resumen de la inscripción."""
        paciente = getattr(
            self.__paciente, "get_nombre", lambda: str(self.__paciente)
        )()
        programa = getattr(
            self.__programa, "get_nombre", lambda: str(self.__programa)
        )()
        return (
            f"#{self.__id or '-'} {paciente} -> {programa} | Valoraciones: "
            f"{len(self.__valoraciones)} | Promedio: {self.promedio():.2f}"
        )

    def __str__(self) -> str:
        return self.mostrar_info()
