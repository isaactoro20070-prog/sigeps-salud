# SIGEPS — Sistema de Gestión de Programas de Salud

**Proyecto Final Integrador — Programación I**
Universidad Libre, Seccional Pereira · Facultad de Ingeniería · Ingeniería de Sistemas
Docente: Diana Carolina Romero Cárdenas · Periodo Académico 1 – 2026

## Integrantes

| Integrante |
|---|
| Isaac Castaño Toro |
| Juan Camilo Bernal |
| Brayan Sanchez Bólivar |
| Angie Rincón Giraldo |

## Descripción

SIGEPS es un programa de consola en Python que permite a una IPS (Institución Prestadora de Servicios de Salud) gestionar:

- **Pacientes** y **médicos**.
- **Programas de salud** de control de enfermedades crónicas y de seguimiento (hipertensión, diabetes, control prenatal, riesgo cardiovascular), cada uno con cupo máximo y médico responsable.
- **Inscripciones** de pacientes en programas, con control de cupos y sin duplicados.
- **Valoraciones** de cada control con un puntaje de evolución de 0.0 a 5.0 y el cálculo automático del promedio, para detectar **pacientes en riesgo**.

Los datos se guardan en **MySQL** (base de datos `sigeps_salud`) con el **patrón repositorio**: las clases de dominio no conocen SQL.

El proyecto sigue la estructura del enunciado *Sistema de Gestión Académica (SGA)*, adaptada al sector salud con una equivalencia uno a uno:

| SGA (enunciado) | SIGEPS | Relación principal |
|---|---|---|
| Persona (abstracta) | `Persona` (abstracta) | Base de herencia |
| Estudiante | `Paciente` | Hereda de Persona; se inscribe en programas |
| Docente | `Medico` | Hereda de Persona; dirige programas (asociación 1 → *) |
| Curso | `ProgramaSalud` | Tiene un médico (asociación 0..1) |
| Matricula | `Inscripcion` | Une Paciente y Programa (muchos ↔ muchos); composición con Valoracion |
| Calificacion | `Valoracion` | Parte de Inscripcion; puntaje 0.0 a 5.0 validado |
| GestorEstudiantes | `GestorPacientes` | Agregación con Paciente (1 → *) |
| GestorCursos | `GestorProgramas` | Asociación con programas (1 → *) e inscripciones |

## Pilares de POO aplicados

| Pilar | Dónde |
|---|---|
| Abstracción | `Persona` hereda de `ABC` y declara `mostrar_info()` como `@abstractmethod`. |
| Encapsulamiento | Todos los atributos son privados (`self.__nombre`) con getters y setters que validan y lanzan `ValueError`. |
| Herencia | `Paciente(Persona)` y `Medico(Persona)` llaman a `super().__init__()`. |
| Polimorfismo | `mostrar_info()` se comporta distinto en `Persona`, `Paciente` y `Medico`. |
| Relaciones | Asociación (`ProgramaSalud`—`Medico`), agregación (`GestorPacientes`◇`Paciente`) y composición (`Inscripcion`◆`Valoracion`). |

## Diagrama de clases UML

![Diagrama de clases](diagramas/diagrama_clases.png)

Fuente editable: [`diagramas/diagrama_clases.puml`](diagramas/diagrama_clases.puml) (PlantUML).

## Estructura del repositorio

```
sigeps-salud/
├── modelos/                     # Clases de dominio (no conocen SQL)
│   ├── persona.py               # Persona (abstracta)
│   ├── paciente.py              # Paciente(Persona)
│   ├── medico.py                # Medico(Persona)
│   ├── programa_salud.py        # ProgramaSalud
│   ├── inscripcion.py           # Inscripcion
│   └── valoracion.py            # Valoracion
├── servicios/
│   ├── gestor_pacientes.py      # GestorPacientes
│   ├── gestor_programas.py      # GestorProgramas
│   ├── paciente_repositorio.py  # Repositorios MySQL
│   ├── medico_repositorio.py
│   ├── programa_repositorio.py
│   └── inscripcion_repositorio.py
├── database/
│   ├── sigeps_salud.sql         # Script de creación de la BD + datos de ejemplo
│   ├── conexion.py              # obtener_conexion(), ejecutar_sentencia(), consultar()
│   └── config_bd.example.py     # Plantilla de credenciales (copiar como config_bd.py)
├── pruebas/
│   └── test_sistema.py          # 12 pruebas con pytest
├── diagramas/
│   ├── diagrama_clases.puml
│   └── diagrama_clases.png
├── capturas/                    # Capturas del sistema, pytest y pylint
├── main.py                      # Menú principal
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.10 o superior (marcar *Add to PATH* al instalar).
- MySQL Community Server 8 o superior y MySQL Workbench.
- Visual Studio Code (recomendado) con las extensiones Python y Pylint.

## Instalación

```bash
git clone https://github.com/isaactoro20070-prog/sigeps-salud.git
cd sigeps-salud
pip install -r requirements.txt
python -c "import mysql.connector; print('MySQL OK')"
```

### Configurar la base de datos (solo una vez)

1. Abra **MySQL Workbench**, conéctese a su servidor local y ejecute el script `database/sigeps_salud.sql`
   (*File → Open SQL Script → Execute*). También puede hacerlo desde la terminal:
   ```bash
   mysql -u root -p < database/sigeps_salud.sql
   ```
2. Copie `database/config_bd.example.py` como `database/config_bd.py` y escriba su contraseña de MySQL.
   Este archivo está en `.gitignore` y **no se sube a GitHub**.

## Uso

```bash
python main.py
```

Menú principal (bucle `while True` protegido con `try/except`):

```
================================================================
   SIGEPS - Sistema de Gestión de Programas de Salud
================================================================
   1. Pacientes
   2. Programas de salud y médicos
   3. Inscripciones y valoraciones
   4. Reportes
   5. Salir
```

| Opción | Funciones |
|---|---|
| 1. Pacientes | Registrar, listar, buscar y retirar pacientes. |
| 2. Programas de salud y médicos | Crear y listar programas (con cupos libres), registrar y listar médicos, asignar médico a un programa. |
| 3. Inscripciones y valoraciones | Inscribir paciente en programa, registrar valoración de control (0.0 a 5.0), ver valoraciones. |
| 4. Reportes | Pacientes por programa con promedio, programas por médico, pacientes en riesgo (promedio < 3.0). |
| 5. Salir | Cierra el sistema. |

### Capturas

| Menú principal | Inscripción y valoraciones |
|---|---|
| ![Menú](capturas/menu_principal.png) | ![Inscripción](capturas/inscripcion_valoracion.png) |

| Reportes | Manejo de errores |
|---|---|
| ![Reportes](capturas/reportes.png) | ![Errores](capturas/errores.png) |

## Pruebas

```bash
pytest pruebas/ -v
```

12 pruebas unitarias: datos válidos, `Persona` abstracta, nombre vacío, correo inválido, puntaje 6.0 (`ValueError`), estado clínico, herencia, polimorfismo, asociación médico–programa, promedio (composición), agregación en el gestor y cupo lleno.

![pytest](capturas/pytest.png)

## Calidad de código

```bash
pylint modelos/ servicios/
black modelos/ servicios/
```

Puntuación de Pylint: **10.00/10** (antes de la mejora: 9.93/10). Pylint detectó código duplicado en los repositorios (*duplicate-code*); se resolvió centralizando la conexión, ejecución y `commit()` en `ejecutar_sentencia()` y `consultar()` de `database/conexion.py`.

![pylint](capturas/pylint.png)

## Herramientas

Python 3 · Visual Studio Code · Git y GitHub · PlantUML · MySQL Server y MySQL Workbench · mysql-connector-python · pytest · Pylint · Black.
