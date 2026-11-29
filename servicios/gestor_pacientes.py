"""Servicio GestorPacientes: administra la lista de pacientes en memoria."""

from modelos.paciente import Paciente


class GestorPacientes:
    """Agrupa pacientes (AGREGACIÓN, equivale a GestorEstudiantes).

    El gestor contiene a los pacientes, pero los pacientes existen de forma
    independiente: si el gestor desaparece, los objetos Paciente siguen
    existiendo (y también en la base de datos).
    """

    def __init__(self):
        self.__pacientes = []  # agrega objetos Paciente (1 gestor -> * pacientes)

    def registrar(self, paciente: Paciente) -> None:
        """Agrega un paciente validando tipo e identificación única."""
        if not isinstance(paciente, Paciente):
            raise TypeError("Solo se pueden registrar objetos Paciente.")
        if self.buscar(paciente.get_id()) is not None:
            raise ValueError(f"Ya existe un paciente con ID {paciente.get_id()}.")
        self.__pacientes.append(paciente)

    def buscar(self, identificacion: str):
        """Busca un paciente por identificación; devuelve None si no existe."""
        identificacion = str(identificacion).strip()
        for paciente in self.__pacientes:
            if paciente.get_id() == identificacion:
                return paciente
        return None

    def listar(self) -> list:
        """Devuelve una copia de los pacientes ordenados por nombre."""
        return sorted(self.__pacientes, key=lambda p: p.get_nombre())

    def eliminar(self, identificacion: str) -> bool:
        """Quita un paciente del gestor; devuelve True si existía."""
        paciente = self.buscar(identificacion)
        if paciente is None:
            return False
        self.__pacientes.remove(paciente)
        return True

    def cantidad(self) -> int:
        """Número de pacientes registrados."""
        return len(self.__pacientes)
