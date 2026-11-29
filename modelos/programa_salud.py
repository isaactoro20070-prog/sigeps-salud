"""Clase ProgramaSalud: programa de control al que se inscriben pacientes."""


class ProgramaSalud:
    """Programa de salud de la IPS (equivale a Curso en el SGA).

    Ejemplos: 'Control de Hipertensión', 'Control Prenatal'.
    Tiene un médico responsable mediante una ASOCIACIÓN: el programa conoce
    al médico, pero ninguno depende del ciclo de vida del otro.
    """

    def __init__(
        self, codigo: str, nombre: str, sesiones: int = 4, cupo_maximo: int = 30
    ):
        self.__codigo = ""
        self.__nombre = ""
        self.__sesiones = 0
        self.__cupo_maximo = 0
        self.__medico = None  # asociación: puede o no tener médico (0..1)
        self.__set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_sesiones(sesiones)
        self.set_cupo_maximo(cupo_maximo)

    def get_codigo(self) -> str:
        """Devuelve el código del programa."""
        return self.__codigo

    def __set_codigo(self, codigo: str) -> None:
        """El código solo se asigna al crear el programa (no cambia)."""
        codigo = str(codigo).strip().upper()
        if not codigo:
            raise ValueError("El código del programa no puede estar vacío.")
        self.__codigo = codigo

    def get_nombre(self) -> str:
        """Devuelve el nombre del programa."""
        return self.__nombre

    def set_nombre(self, nombre: str) -> None:
        """Asigna el nombre (no puede estar vacío)."""
        nombre = str(nombre).strip()
        if not nombre:
            raise ValueError("El nombre del programa no puede estar vacío.")
        self.__nombre = nombre

    def get_sesiones(self) -> int:
        """Devuelve el número de sesiones de control del programa."""
        return self.__sesiones

    def set_sesiones(self, sesiones: int) -> None:
        """Asigna las sesiones (entero mayor que cero)."""
        sesiones = int(sesiones)
        if sesiones <= 0:
            raise ValueError("Las sesiones deben ser mayores que cero.")
        self.__sesiones = sesiones

    def get_cupo_maximo(self) -> int:
        """Devuelve el cupo máximo de pacientes."""
        return self.__cupo_maximo

    def set_cupo_maximo(self, cupo: int) -> None:
        """Asigna el cupo máximo (entero mayor que cero)."""
        cupo = int(cupo)
        if cupo <= 0:
            raise ValueError("El cupo máximo debe ser mayor que cero.")
        self.__cupo_maximo = cupo

    def asignar_medico(self, medico) -> None:
        """Asocia un médico responsable y actualiza la lista del médico."""
        if self.__medico is not None:
            self.__medico.quitar_programa(self)
        self.__medico = medico
        if medico is not None:
            medico.agregar_programa(self)

    def get_medico(self):
        """Devuelve el médico responsable o None si no tiene."""
        return self.__medico

    def mostrar_info(self) -> str:
        """Resumen del programa."""
        medico = self.__medico.get_nombre() if self.__medico else "Sin asignar"
        return (
            f"[{self.__codigo}] {self.__nombre} | Sesiones: {self.__sesiones}"
            f" | Cupo: {self.__cupo_maximo} | Médico: {medico}"
        )

    def __str__(self) -> str:
        return self.mostrar_info()
