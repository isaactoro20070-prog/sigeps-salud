"""Punto de entrada del sistema SIGEPS (versión de prueba de modelos)."""

from modelos.paciente import Paciente
from modelos.medico import Medico


def main() -> None:
    """Prueba rápida de herencia y polimorfismo."""
    personas = [
        Paciente("1088001", "Laura Gómez", "laura@correo.com", "HC-0001", "Nueva EPS"),
        Medico("70111", "Carlos Ríos", "crios@ips.com", "Medicina Interna", "RM-5521"),
    ]
    for persona in personas:
        print(persona.mostrar_info())


if __name__ == "__main__":
    main()
