"""Clase Valoracion: resultado de un control dentro de una inscripción."""

PUNTAJE_MINIMO = 0.0
PUNTAJE_MAXIMO = 5.0


class Valoracion:
    """Valoración de evolución clínica (equivale a Calificacion en el SGA).

    Registra el nombre de la actividad o control (por ejemplo,
    'Control de tensión arterial') y un puntaje de evolución entre 0.0 y 5.0,
    donde 0.0 es estado crítico y 5.0 es meta clínica alcanzada.
    Es parte de una Inscripcion (composición): nace y muere con ella.
    """

    def __init__(self, actividad: str, puntaje: float):
        self.__actividad = ""
        self.__puntaje = 0.0
        self.set_actividad(actividad)
        self.set_puntaje(puntaje)

    def get_actividad(self) -> str:
        """Devuelve el nombre de la actividad o control."""
        return self.__actividad

    def set_actividad(self, actividad: str) -> None:
        """Asigna la actividad validando que no esté vacía."""
        actividad = str(actividad).strip()
        if not actividad:
            raise ValueError("La actividad de la valoración no puede estar vacía.")
        self.__actividad = actividad

    def get_puntaje(self) -> float:
        """Devuelve el puntaje de evolución."""
        return self.__puntaje

    def set_puntaje(self, puntaje: float) -> None:
        """Asigna el puntaje validando el rango 0.0 a 5.0 (lanza ValueError)."""
        try:
            puntaje = float(puntaje)
        except (TypeError, ValueError) as error:
            raise ValueError("El puntaje debe ser un número.") from error
        if not PUNTAJE_MINIMO <= puntaje <= PUNTAJE_MAXIMO:
            raise ValueError(
                f"El puntaje {puntaje} está fuera del rango "
                f"{PUNTAJE_MINIMO} a {PUNTAJE_MAXIMO}."
            )
        self.__puntaje = puntaje

    def get_estado(self) -> str:
        """Interpreta el puntaje como un estado clínico legible."""
        if self.__puntaje < 2.0:
            return "Crítico"
        if self.__puntaje < 3.5:
            return "En riesgo"
        return "Estable"

    def __str__(self) -> str:
        return f"{self.__actividad}: {self.__puntaje:.1f} ({self.get_estado()})"
