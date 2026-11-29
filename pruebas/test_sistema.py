"""Pruebas unitarias del sistema SIGEPS.

Ejecutar desde la carpeta del proyecto:  pytest pruebas/ -v
Estas pruebas no necesitan MySQL: verifican la lógica de las clases.
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# pylint: disable=wrong-import-position
from modelos.inscripcion import Inscripcion
from modelos.medico import Medico
from modelos.paciente import Paciente
from modelos.persona import Persona
from modelos.programa_salud import ProgramaSalud
from modelos.valoracion import Valoracion
from servicios.gestor_pacientes import GestorPacientes
from servicios.gestor_programas import GestorProgramas


@pytest.fixture
def paciente():
    """Paciente de ejemplo."""
    return Paciente("1088123456", "Laura Gómez", "laura@correo.com", "HC-0001", "Nueva EPS")


@pytest.fixture
def medico():
    """Médico de ejemplo."""
    return Medico("70111222", "Carlos Ríos", "crios@ips.com", "Medicina Interna", "RM-5521")


# ---------- Abstracción y encapsulamiento ----------
def test_paciente_valido(paciente):
    """Un paciente válido guarda sus datos y se leen con getters."""
    assert paciente.get_nombre() == "Laura Gómez"
    assert paciente.get_historia_clinica() == "HC-0001"
    assert paciente.get_eps() == "Nueva EPS"


def test_persona_es_abstracta():
    """Persona no se puede instanciar directamente (abstracción)."""
    with pytest.raises(TypeError):
        Persona("1", "Nadie", "nadie@correo.com")  # pylint: disable=abstract-class-instantiated


def test_nombre_vacio_lanza_error(paciente):
    """El setter de nombre rechaza valores vacíos (encapsulamiento)."""
    with pytest.raises(ValueError):
        paciente.set_nombre("   ")


def test_email_invalido_lanza_error():
    """No se acepta un correo sin '@'."""
    with pytest.raises(ValueError):
        Medico("1", "Ana Pérez", "correo-invalido", "Pediatría")


# ---------- Validación de Valoracion (Calificacion) ----------
def test_valoracion_invalida():
    """Un puntaje de 6.0 está fuera del rango y debe lanzar ValueError."""
    with pytest.raises(ValueError):
        Valoracion("Control de tensión arterial", 6.0)


def test_valoracion_estado():
    """El estado clínico se interpreta según el puntaje."""
    assert Valoracion("Glucosa", 1.5).get_estado() == "Crítico"
    assert Valoracion("Glucosa", 3.0).get_estado() == "En riesgo"
    assert Valoracion("Glucosa", 4.5).get_estado() == "Estable"


# ---------- Herencia y polimorfismo ----------
def test_herencia(paciente, medico):
    """Paciente y Medico son Persona y reutilizan sus métodos."""
    assert isinstance(paciente, Persona)
    assert isinstance(medico, Persona)
    assert medico.get_email() == "crios@ips.com"


def test_mostrar_info_polimorfismo(paciente, medico):
    """El mismo método produce información distinta en cada clase."""
    assert paciente.mostrar_info() != medico.mostrar_info()
    assert "[PACIENTE]" in paciente.mostrar_info()
    assert "[MÉDICO]" in medico.mostrar_info()


# ---------- Relaciones ----------
def test_asociacion_medico_programa(medico):
    """Asociación 1 médico -> * programas."""
    hta = ProgramaSalud("HTA-01", "Control de Hipertensión", 6, 30)
    dm2 = ProgramaSalud("DM2-01", "Control de Diabetes", 6, 25)
    hta.asignar_medico(medico)
    dm2.asignar_medico(medico)
    assert hta.get_medico() is medico
    assert len(medico.get_programas()) == 2


def test_promedio_correcto(paciente):
    """Composición: la inscripción crea sus valoraciones y calcula el promedio."""
    inscripcion = Inscripcion(paciente, "HTA-01")
    inscripcion.agregar_valoracion("Tensión arterial", 4.0)
    inscripcion.agregar_valoracion("Adherencia al tratamiento", 5.0)
    assert inscripcion.promedio() == 4.5
    assert len(inscripcion.get_valoraciones()) == 2


def test_agregacion_gestor_pacientes(paciente):
    """Agregación: el gestor agrupa pacientes y no permite duplicados."""
    gestor = GestorPacientes()
    gestor.registrar(paciente)
    assert gestor.cantidad() == 1
    with pytest.raises(ValueError):
        gestor.registrar(paciente)


def test_cupo_lleno_lanza_error(paciente):
    """No se puede inscribir a más pacientes que el cupo máximo."""
    gestor = GestorProgramas()
    programa = ProgramaSalud("PRE-01", "Control Prenatal", 8, 1)
    gestor.registrar_programa(programa)
    gestor.inscribir(paciente, programa)
    otro = Paciente("24556677", "Rosa Cardona", "rosa@correo.com", "HC-0003")
    with pytest.raises(ValueError):
        gestor.inscribir(otro, programa)
