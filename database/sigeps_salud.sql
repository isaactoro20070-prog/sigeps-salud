-- =====================================================================
-- SIGEPS - Sistema de Gestion de Programas de Salud
-- Script de creacion de la base de datos (MySQL 8+)
-- Ejecutar en MySQL Workbench (File > Open SQL Script > Execute)
-- o en terminal: mysql -u root -p < database/sigeps_salud.sql
-- =====================================================================

CREATE DATABASE IF NOT EXISTS sigeps_salud
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sigeps_salud;

-- Pacientes (equivale a la tabla estudiantes del SGA)
CREATE TABLE IF NOT EXISTS pacientes (
  id                VARCHAR(20)  PRIMARY KEY,
  nombre            VARCHAR(120) NOT NULL,
  email             VARCHAR(120) NOT NULL,
  historia_clinica  VARCHAR(30)  NOT NULL UNIQUE,
  eps               VARCHAR(120),
  puntaje_promedio  DECIMAL(3,2) NOT NULL DEFAULT 0.00
);

-- Medicos (equivale a la tabla docentes del SGA)
CREATE TABLE IF NOT EXISTS medicos (
  id               VARCHAR(20)  PRIMARY KEY,
  nombre           VARCHAR(120) NOT NULL,
  email            VARCHAR(120) NOT NULL,
  especialidad     VARCHAR(120),
  registro_medico  VARCHAR(80)
);

-- Programas de salud (equivale a cursos). Asociacion con medicos.
CREATE TABLE IF NOT EXISTS programas (
  codigo       VARCHAR(20)  PRIMARY KEY,
  nombre       VARCHAR(120) NOT NULL,
  sesiones     INT DEFAULT 4,
  cupo_maximo  INT DEFAULT 30,
  medico_id    VARCHAR(20),
  FOREIGN KEY (medico_id) REFERENCES medicos(id) ON DELETE SET NULL
);

-- Inscripciones (equivale a matriculas). Relacion muchos a muchos.
CREATE TABLE IF NOT EXISTS inscripciones (
  id               INT AUTO_INCREMENT PRIMARY KEY,
  paciente_id      VARCHAR(20) NOT NULL,
  programa_codigo  VARCHAR(20) NOT NULL,
  FOREIGN KEY (paciente_id) REFERENCES pacientes(id),
  FOREIGN KEY (programa_codigo) REFERENCES programas(codigo),
  UNIQUE KEY uq_inscripcion (paciente_id, programa_codigo)
);

-- Valoraciones (equivale a calificaciones). Composicion con inscripciones:
-- al borrar la inscripcion se borran sus valoraciones (ON DELETE CASCADE).
CREATE TABLE IF NOT EXISTS valoraciones (
  id              INT AUTO_INCREMENT PRIMARY KEY,
  inscripcion_id  INT NOT NULL,
  actividad       VARCHAR(80) NOT NULL,
  puntaje         DECIMAL(3,1) NOT NULL,
  CONSTRAINT chk_puntaje CHECK (puntaje >= 0.0 AND puntaje <= 5.0),
  FOREIGN KEY (inscripcion_id) REFERENCES inscripciones(id) ON DELETE CASCADE
);

-- ---------------------------------------------------------------------
-- Datos de ejemplo (se insertan solo si no existen)
-- ---------------------------------------------------------------------
INSERT IGNORE INTO medicos VALUES
  ('70111222', 'Carlos Andres Rios',   'carlos.rios@ipsvida.com',  'Medicina Interna', 'RM-66-5521'),
  ('42888999', 'Martha Lucia Osorio',  'martha.osorio@ipsvida.com', 'Ginecobstetricia', 'RM-66-7340'),
  ('10223344', 'Julian Esteban Marin', 'julian.marin@ipsvida.com',  'Endocrinologia',   'RM-66-8102');

INSERT IGNORE INTO programas VALUES
  ('HTA-01', 'Control de Hipertension Arterial', 6, 30, '70111222'),
  ('DM2-01', 'Control de Diabetes Tipo 2',       6, 25, '10223344'),
  ('PRE-01', 'Control Prenatal',                 8, 20, '42888999'),
  ('CRV-01', 'Riesgo Cardiovascular',            4, 30, '70111222');

INSERT IGNORE INTO pacientes VALUES
  ('1088123456', 'Laura Gomez Arias',  'laura.gomez@correo.com',  'HC-0001', 'Nueva EPS',  0.00),
  ('1088654321', 'Andres Lopez Mejia', 'andres.lopez@correo.com', 'HC-0002', 'Sanitas',    0.00),
  ('24556677',   'Rosa Elena Cardona', 'rosa.cardona@correo.com', 'HC-0003', 'Salud Total', 0.00);
