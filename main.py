"""SIGEPS - Sistema de Gestión de Programas de Salud.

Punto de entrada del sistema: menú de consola con 5 opciones que usa los
gestores (lógica en memoria) y los repositorios (persistencia en MySQL).
Ejecutar con:  python main.py
"""

from mysql.connector import Error as ErrorMySQL

from modelos.medico import Medico
from modelos.paciente import Paciente
from modelos.programa_salud import ProgramaSalud
from servicios.gestor_pacientes import GestorPacientes
from servicios.gestor_programas import GestorProgramas
from servicios.inscripcion_repositorio import InscripcionRepositorio
from servicios.medico_repositorio import MedicoRepositorio
from servicios.paciente_repositorio import PacienteRepositorio
from servicios.programa_repositorio import ProgramaRepositorio

LINEA = "=" * 64


def pedir_texto(mensaje: str) -> str:
    """Pide un texto obligatorio; repite mientras llegue vacío."""
    while True:
        valor = input(f"  {mensaje}: ").strip()
        if valor:
            return valor
        print("  ! Este dato es obligatorio.")


def pedir_entero(mensaje: str) -> int:
    """Pide un número entero; repite si el usuario escribe algo inválido."""
    while True:
        try:
            return int(input(f"  {mensaje}: "))
        except ValueError:
            print("  ! Debe escribir un número entero.")


def pedir_decimal(mensaje: str) -> float:
    """Pide un número decimal (acepta coma o punto)."""
    while True:
        try:
            return float(input(f"  {mensaje}: ").replace(",", "."))
        except ValueError:
            print("  ! Debe escribir un número (ejemplo: 4.5).")


def pausar() -> None:
    """Espera a que el usuario presione Enter."""
    input("\n  Presione Enter para continuar...")


class SistemaSIGEPS:
    """Coordina el menú, los gestores en memoria y los repositorios MySQL."""

    def __init__(self):
        self.gestor_pacientes = GestorPacientes()
        self.gestor_programas = GestorProgramas()
        self.medicos = {}
        self.repo_pacientes = PacienteRepositorio()
        self.repo_medicos = MedicoRepositorio()
        self.repo_programas = ProgramaRepositorio()
        self.repo_inscripciones = InscripcionRepositorio()

    # ------------------------------------------------------------------
    # Carga inicial desde MySQL
    # ------------------------------------------------------------------
    def cargar_datos(self) -> None:
        """Lee la base de datos y reconstruye los objetos y sus relaciones."""
        self.medicos = {m.get_id(): m for m in self.repo_medicos.listar_todos()}
        for paciente in self.repo_pacientes.listar_todos():
            self.gestor_pacientes.registrar(paciente)
        for programa in self.repo_programas.listar_todos(self.medicos):
            self.gestor_programas.registrar_programa(programa)
        pacientes = {p.get_id(): p for p in self.gestor_pacientes.listar()}
        programas = {
            p.get_codigo(): p for p in self.gestor_programas.listar_programas()
        }
        for inscripcion in self.repo_inscripciones.listar_todos(pacientes, programas):
            self.gestor_programas.agregar_inscripcion(inscripcion)

    # ------------------------------------------------------------------
    # Menú principal
    # ------------------------------------------------------------------
    def ejecutar(self) -> None:
        """Bucle principal: nunca se cae por una entrada incorrecta."""
        opciones = {
            "1": self.menu_pacientes,
            "2": self.menu_programas,
            "3": self.menu_inscripciones,
            "4": self.menu_reportes,
        }
        while True:
            print(
                f"\n{LINEA}\n   SIGEPS - Sistema de Gestión de Programas de Salud\n{LINEA}"
            )
            print("   1. Pacientes\n   2. Programas de salud y médicos")
            print("   3. Inscripciones y valoraciones\n   4. Reportes\n   5. Salir")
            opcion = input("\n  Seleccione una opción: ").strip()
            if opcion == "5":
                print("\n  Gracias por usar SIGEPS. ¡Hasta pronto!")
                break
            accion = opciones.get(opcion)
            if accion is None:
                print("  ! Opción inválida. Escriba un número del 1 al 5.")
                continue
            self.ejecutar_seguro(accion)

    @staticmethod
    def ejecutar_seguro(accion) -> None:
        """Ejecuta una acción atrapando los errores para que el menú no falle."""
        try:
            accion()
        except ValueError as error:
            print(f"  ! Dato inválido: {error}")
        except ConnectionError as error:
            print(f"  ! Problema de conexión: {error}")
        except ErrorMySQL as error:
            print(f"  ! Error de base de datos: {error.msg}")

    @staticmethod
    def submenu(titulo: str, opciones: list) -> str:
        """Muestra un submenú y devuelve la opción elegida."""
        print(f"\n--- {titulo} ---")
        for numero, texto in enumerate(opciones, start=1):
            print(f"   {numero}. {texto}")
        print("   0. Volver")
        return input("  Opción: ").strip()

    # ------------------------------------------------------------------
    # 1. Pacientes
    # ------------------------------------------------------------------
    def menu_pacientes(self) -> None:
        """Submenú de pacientes."""
        acciones = {
            "1": self.registrar_paciente,
            "2": self.listar_pacientes,
            "3": self.buscar_paciente,
            "4": self.eliminar_paciente,
        }
        opcion = self.submenu(
            "PACIENTES",
            [
                "Registrar paciente",
                "Listar pacientes",
                "Buscar paciente",
                "Retirar paciente",
            ],
        )
        if opcion in acciones:
            self.ejecutar_seguro(acciones[opcion])
            pausar()

    def registrar_paciente(self) -> None:
        """Crea un paciente, lo agrega al gestor y lo guarda en MySQL."""
        paciente = Paciente(
            pedir_texto("Identificación"),
            pedir_texto("Nombre completo"),
            pedir_texto("Correo electrónico"),
            pedir_texto("Código de historia clínica"),
            input("  EPS (opcional): "),
        )
        self.gestor_pacientes.registrar(paciente)
        try:
            self.repo_pacientes.guardar(paciente)
        except (ConnectionError, ErrorMySQL):
            self.gestor_pacientes.eliminar(paciente.get_id())
            raise
        print(f"  [OK] Paciente registrado:\n    {paciente.mostrar_info()}")

    def listar_pacientes(self) -> None:
        """Muestra todos los pacientes (polimorfismo con mostrar_info)."""
        pacientes = self.gestor_pacientes.listar()
        if not pacientes:
            print("  No hay pacientes registrados.")
        for paciente in pacientes:
            print(f"  - {paciente.mostrar_info()}")

    def buscar_paciente(self) -> None:
        """Busca un paciente y muestra sus inscripciones."""
        paciente = self.gestor_pacientes.buscar(pedir_texto("Identificación"))
        if paciente is None:
            print("  No existe un paciente con esa identificación.")
            return
        print(f"  {paciente.mostrar_info()}")
        for inscripcion in self.gestor_programas.inscripciones_de_paciente(
            paciente.get_id()
        ):
            print(f"    · {inscripcion.mostrar_info()}")

    def eliminar_paciente(self) -> None:
        """Retira un paciente del sistema y de la base de datos."""
        identificacion = pedir_texto("Identificación del paciente a retirar")
        if self.gestor_pacientes.buscar(identificacion) is None:
            print("  No existe un paciente con esa identificación.")
            return
        self.repo_pacientes.eliminar(identificacion)
        self.gestor_programas.eliminar_inscripciones_de_paciente(identificacion)
        self.gestor_pacientes.eliminar(identificacion)
        print("  [OK] Paciente retirado junto con sus inscripciones y valoraciones.")

    # ------------------------------------------------------------------
    # 2. Programas de salud y médicos
    # ------------------------------------------------------------------
    def menu_programas(self) -> None:
        """Submenú de programas y médicos."""
        acciones = {
            "1": self.crear_programa,
            "2": self.listar_programas,
            "3": self.registrar_medico,
            "4": self.listar_medicos,
            "5": self.asignar_medico,
        }
        opcion = self.submenu(
            "PROGRAMAS DE SALUD Y MÉDICOS",
            [
                "Crear programa",
                "Listar programas",
                "Registrar médico",
                "Listar médicos",
                "Asignar médico a programa",
            ],
        )
        if opcion in acciones:
            self.ejecutar_seguro(acciones[opcion])
            pausar()

    def crear_programa(self) -> None:
        """Crea un programa de salud y lo guarda en MySQL."""
        programa = ProgramaSalud(
            pedir_texto("Código (ej. HTA-02)"),
            pedir_texto("Nombre del programa"),
            pedir_entero("Número de sesiones de control"),
            pedir_entero("Cupo máximo de pacientes"),
        )
        self.gestor_programas.registrar_programa(programa)
        self.repo_programas.guardar(programa)
        print(f"  [OK] Programa creado: {programa.mostrar_info()}")

    def listar_programas(self) -> None:
        """Muestra los programas con sus cupos disponibles."""
        programas = self.gestor_programas.listar_programas()
        if not programas:
            print("  No hay programas registrados.")
        for programa in programas:
            libres = self.gestor_programas.cupos_disponibles(programa)
            print(f"  - {programa.mostrar_info()} | Cupos libres: {libres}")

    def registrar_medico(self) -> None:
        """Crea un médico y lo guarda en MySQL."""
        medico = Medico(
            pedir_texto("Identificación"),
            pedir_texto("Nombre completo"),
            pedir_texto("Correo electrónico"),
            pedir_texto("Especialidad"),
            input("  Registro médico (opcional): "),
        )
        if medico.get_id() in self.medicos:
            raise ValueError("Ya existe un médico con esa identificación.")
        self.repo_medicos.guardar(medico)
        self.medicos[medico.get_id()] = medico
        print(f"  [OK] Médico registrado:\n    {medico.mostrar_info()}")

    def listar_medicos(self) -> None:
        """Muestra los médicos (polimorfismo con mostrar_info)."""
        if not self.medicos:
            print("  No hay médicos registrados.")
        for medico in self.medicos.values():
            print(f"  - {medico.mostrar_info()}")

    def asignar_medico(self) -> None:
        """Asociación: asigna un médico responsable a un programa."""
        programa = self.gestor_programas.buscar_programa(
            pedir_texto("Código del programa")
        )
        medico = self.medicos.get(pedir_texto("Identificación del médico"))
        if programa is None or medico is None:
            print("  ! Programa o médico no encontrado.")
            return
        programa.asignar_medico(medico)
        self.repo_programas.guardar(programa)
        print(f"  [OK] {medico.get_nombre()} ahora dirige {programa.get_nombre()}.")

    # ------------------------------------------------------------------
    # 3. Inscripciones y valoraciones
    # ------------------------------------------------------------------
    def menu_inscripciones(self) -> None:
        """Submenú de inscripciones."""
        acciones = {
            "1": self.inscribir_paciente,
            "2": self.registrar_valoracion,
            "3": self.ver_valoraciones,
        }
        opcion = self.submenu(
            "INSCRIPCIONES Y VALORACIONES",
            [
                "Inscribir paciente en programa",
                "Registrar valoración de control",
                "Ver valoraciones de una inscripción",
            ],
        )
        if opcion in acciones:
            self.ejecutar_seguro(acciones[opcion])
            pausar()

    def __pedir_inscripcion(self):
        """Pide paciente y programa y devuelve la inscripción existente."""
        id_paciente = pedir_texto("Identificación del paciente")
        codigo = pedir_texto("Código del programa")
        inscripcion = self.gestor_programas.buscar_inscripcion(id_paciente, codigo)
        if inscripcion is None:
            print("  ! El paciente no está inscrito en ese programa.")
        return inscripcion

    def inscribir_paciente(self) -> None:
        """Inscribe un paciente en un programa validando el cupo."""
        paciente = self.gestor_pacientes.buscar(
            pedir_texto("Identificación del paciente")
        )
        programa = self.gestor_programas.buscar_programa(
            pedir_texto("Código del programa")
        )
        if paciente is None or programa is None:
            print("  ! Paciente o programa no encontrado.")
            return
        inscripcion = self.gestor_programas.inscribir(paciente, programa)
        self.repo_inscripciones.guardar(inscripcion)
        print(f"  [OK] Inscripción creada: {inscripcion.mostrar_info()}")

    def registrar_valoracion(self) -> None:
        """Composición: la valoración se crea dentro de la inscripción."""
        inscripcion = self.__pedir_inscripcion()
        if inscripcion is None:
            return
        valoracion = inscripcion.agregar_valoracion(
            pedir_texto("Actividad o control (ej. Tensión arterial)"),
            pedir_decimal("Puntaje de evolución (0.0 a 5.0)"),
        )
        self.repo_inscripciones.guardar_valoracion(inscripcion, valoracion)
        self.actualizar_promedio(inscripcion.get_paciente())
        print(f"  [OK] Valoración registrada: {valoracion}")
        print(f"    Promedio en el programa: {inscripcion.promedio():.2f}")

    def actualizar_promedio(self, paciente: Paciente) -> None:
        """Recalcula y guarda el promedio general de evolución del paciente."""
        promedio = self.gestor_programas.promedio_paciente(paciente.get_id())
        paciente.set_puntaje_promedio(promedio)
        self.repo_pacientes.actualizar_promedio(paciente.get_id(), promedio)

    def ver_valoraciones(self) -> None:
        """Muestra todas las valoraciones de una inscripción."""
        inscripcion = self.__pedir_inscripcion()
        if inscripcion is None:
            return
        print(f"  {inscripcion.mostrar_info()}")
        for valoracion in inscripcion.get_valoraciones():
            print(f"    · {valoracion}")

    # ------------------------------------------------------------------
    # 4. Reportes
    # ------------------------------------------------------------------
    def menu_reportes(self) -> None:
        """Submenú de reportes."""
        acciones = {
            "1": self.reporte_por_programa,
            "2": self.reporte_por_medico,
            "3": self.reporte_pacientes_riesgo,
        }
        opcion = self.submenu(
            "REPORTES",
            [
                "Pacientes por programa",
                "Programas por médico",
                "Pacientes en riesgo (promedio < 3.0)",
            ],
        )
        if opcion in acciones:
            self.ejecutar_seguro(acciones[opcion])
            pausar()

    def reporte_por_programa(self) -> None:
        """Lista cada programa con sus pacientes y promedios."""
        for programa in self.gestor_programas.listar_programas():
            inscripciones = self.gestor_programas.inscripciones_de_programa(
                programa.get_codigo()
            )
            print(
                f"\n  {programa.get_codigo()} - {programa.get_nombre()} "
                f"({len(inscripciones)}/{programa.get_cupo_maximo()} pacientes)"
            )
            for inscripcion in inscripciones:
                paciente = inscripcion.get_paciente()
                print(
                    f"    · {paciente.get_nombre():<28} Promedio: {inscripcion.promedio():.2f}"
                )

    def reporte_por_medico(self) -> None:
        """Cardinalidad 1 médico -> * programas."""
        for medico in self.medicos.values():
            programas = (
                ", ".join(p.get_nombre() for p in medico.get_programas()) or "Ninguno"
            )
            print(
                f"  - {medico.get_nombre()} ({medico.get_especialidad()}): {programas}"
            )

    def reporte_pacientes_riesgo(self) -> None:
        """Pacientes con valoraciones cuyo promedio general es menor a 3.0."""
        en_riesgo = [
            p
            for p in self.gestor_pacientes.listar()
            if self.gestor_programas.inscripciones_de_paciente(p.get_id())
            and 0 < p.get_puntaje_promedio() < 3.0
        ]
        if not en_riesgo:
            print("  No hay pacientes en riesgo. ¡Buen trabajo del equipo de salud!")
        for paciente in en_riesgo:
            print(
                f"  [RIESGO] {paciente.get_nombre()} | HC {paciente.get_historia_clinica()}"
                f" | Promedio: {paciente.get_puntaje_promedio():.2f}"
            )


def main() -> None:
    """Inicia el sistema: carga datos de MySQL y muestra el menú."""
    sistema = SistemaSIGEPS()
    try:
        sistema.cargar_datos()
    except (ConnectionError, ErrorMySQL) as error:
        print(f"  ! No se pudo cargar la base de datos: {error}")
        print(
            "  Revise que MySQL esté encendido y que database/config_bd.py sea correcto."
        )
        return
    sistema.ejecutar()


if __name__ == "__main__":
    main()
