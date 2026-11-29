"""Clase base abstracta Persona del sistema SIGEPS."""

from abc import ABC, abstractmethod


class Persona(ABC):
    """Representa a cualquier persona del sistema de salud (paciente o médico).

    Es abstracta: no se puede instanciar directamente, solo a través de sus
    clases hijas. Todos sus atributos son privados (encapsulamiento) y se
    acceden mediante getters y setters que validan los datos.
    """

    def __init__(self, identificacion: str, nombre: str, email: str):
        self.__identificacion = ""
        self.__nombre = ""
        self.__email = ""
        self.set_id(identificacion)
        self.set_nombre(nombre)
        self.set_email(email)

    # ----- Identificación -----
    def get_id(self) -> str:
        """Devuelve el número de identificación (cédula, TI, etc.)."""
        return self.__identificacion

    def set_id(self, identificacion: str) -> None:
        """Asigna la identificación validando que no esté vacía."""
        identificacion = str(identificacion).strip()
        if not identificacion:
            raise ValueError("La identificación no puede estar vacía.")
        self.__identificacion = identificacion

    # ----- Nombre -----
    def get_nombre(self) -> str:
        """Devuelve el nombre completo."""
        return self.__nombre

    def set_nombre(self, nombre: str) -> None:
        """Asigna el nombre validando que no esté vacío."""
        nombre = str(nombre).strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = nombre

    # ----- Email -----
    def get_email(self) -> str:
        """Devuelve el correo electrónico."""
        return self.__email

    def set_email(self, email: str) -> None:
        """Asigna el correo validando un formato mínimo (usuario@dominio)."""
        email = str(email).strip()
        if "@" not in email or email.startswith("@") or email.endswith("@"):
            raise ValueError(f"El correo '{email}' no es válido.")
        self.__email = email

    # ----- Polimorfismo -----
    @abstractmethod
    def mostrar_info(self) -> str:
        """Devuelve la información de la persona.

        Es abstracto: cada clase hija lo redefine con sus propios datos,
        reutilizando esta parte común mediante super().mostrar_info().
        """
        return f"{self.__nombre} | ID: {self.__identificacion} | Email: {self.__email}"

    def __str__(self) -> str:
        return self.mostrar_info()
