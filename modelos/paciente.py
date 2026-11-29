"""Clase Paciente: persona atendida en los programas de salud."""

from modelos.persona import Persona


class Paciente(Persona):
    """Paciente de la IPS. Hereda de Persona (equivale a Estudiante en el SGA).

    Agrega la historia clínica (código), la EPS a la que está afiliado
    (programa) y el puntaje promedio de evolución en sus controles.
    """

    def __init__(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        identificacion: str,
        nombre: str,
        email: str,
        historia_clinica: str,
        eps: str = "Sin EPS",
        puntaje_promedio: float = 0.0,
    ):
        super().__init__(identificacion, nombre, email)
        self.__historia_clinica = ""
        self.__eps = ""
        self.__puntaje_promedio = 0.0
        self.set_historia_clinica(historia_clinica)
        self.set_eps(eps)
        self.set_puntaje_promedio(puntaje_promedio)

    def get_historia_clinica(self) -> str:
        """Devuelve el código de la historia clínica."""
        return self.__historia_clinica

    def set_historia_clinica(self, codigo: str) -> None:
        """Asigna el código de historia clínica (no puede estar vacío)."""
        codigo = str(codigo).strip()
        if not codigo:
            raise ValueError("La historia clínica no puede estar vacía.")
        self.__historia_clinica = codigo

    def get_eps(self) -> str:
        """Devuelve la EPS del paciente."""
        return self.__eps

    def set_eps(self, eps: str) -> None:
        """Asigna la EPS; si llega vacía se registra como 'Sin EPS'."""
        eps = str(eps or "").strip()
        self.__eps = eps if eps else "Sin EPS"

    def get_puntaje_promedio(self) -> float:
        """Devuelve el puntaje promedio de evolución (0.0 a 5.0)."""
        return self.__puntaje_promedio

    def set_puntaje_promedio(self, valor: float) -> None:
        """Asigna el promedio validando que esté entre 0.0 y 5.0."""
        valor = float(valor)
        if not 0.0 <= valor <= 5.0:
            raise ValueError("El puntaje promedio debe estar entre 0.0 y 5.0.")
        self.__puntaje_promedio = round(valor, 2)

    def mostrar_info(self) -> str:
        """Información propia del paciente (polimorfismo)."""
        return (
            f"[PACIENTE] {super().mostrar_info()} | HC: {self.__historia_clinica}"
            f" | EPS: {self.__eps} | Evolución: {self.__puntaje_promedio:.2f}/5.0"
        )
