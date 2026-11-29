"""Clase Medico: profesional responsable de programas de salud."""

from modelos.persona import Persona


class Medico(Persona):
    """Médico de la IPS. Hereda de Persona (equivale a Docente en el SGA).

    Un médico puede dirigir muchos programas de salud (cardinalidad 1 → *).
    La relación es una asociación: si el médico se retira, los programas
    siguen existiendo.
    """

    def __init__(
        self,
        identificacion: str,
        nombre: str,
        email: str,
        especialidad: str,
        registro_medico: str = "Sin registro",
    ):
        super().__init__(identificacion, nombre, email)
        self.__especialidad = ""
        self.__registro_medico = ""
        self.__programas = []
        self.set_especialidad(especialidad)
        self.set_registro_medico(registro_medico)

    def get_especialidad(self) -> str:
        """Devuelve la especialidad médica."""
        return self.__especialidad

    def set_especialidad(self, especialidad: str) -> None:
        """Asigna la especialidad (no puede estar vacía)."""
        especialidad = str(especialidad).strip()
        if not especialidad:
            raise ValueError("La especialidad no puede estar vacía.")
        self.__especialidad = especialidad

    def get_registro_medico(self) -> str:
        """Devuelve el registro médico (título profesional)."""
        return self.__registro_medico

    def set_registro_medico(self, registro: str) -> None:
        """Asigna el registro médico; si llega vacío queda 'Sin registro'."""
        registro = str(registro or "").strip()
        self.__registro_medico = registro if registro else "Sin registro"

    def agregar_programa(self, programa) -> None:
        """Agrega un programa a la lista de programas que dirige."""
        if programa not in self.__programas:
            self.__programas.append(programa)

    def quitar_programa(self, programa) -> None:
        """Quita un programa de la lista (si el programa cambia de médico)."""
        if programa in self.__programas:
            self.__programas.remove(programa)

    def get_programas(self) -> list:
        """Devuelve una copia de la lista de programas que dirige."""
        return list(self.__programas)

    def mostrar_info(self) -> str:
        """Información propia del médico (polimorfismo)."""
        return (
            f"[MÉDICO] Dr(a). {super().mostrar_info()} | Especialidad: "
            f"{self.__especialidad} | Registro: {self.__registro_medico}"
            f" | Programas a cargo: {len(self.__programas)}"
        )
