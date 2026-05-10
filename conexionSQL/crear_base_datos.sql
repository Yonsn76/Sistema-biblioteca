-- ============================================================
-- Script de creacion de base de datos: bblmcds
-- Sistema de Biblioteca
-- ============================================================

CREATE DATABASE IF NOT EXISTS bblmcds
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_spanish_ci;

USE bblmcds;

-- ------------------------------------------------------------
-- Tabla: Libros
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS Libros (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    nro_ingreso         VARCHAR(50),
    fecha               DATE,
    titulo              VARCHAR(255) NOT NULL,
    autor               VARCHAR(255),
    editorial           VARCHAR(255),
    anio_publicacion    INT,
    procedencia         VARCHAR(255),
    precio              DECIMAL(10, 2),
    estado_conservacion VARCHAR(100),
    ejemplares          INT DEFAULT 1
);

-- ------------------------------------------------------------
-- Tabla: prestamos
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS prestamos (
    id_prestamos    INT AUTO_INCREMENT PRIMARY KEY,
    fecha_prestamo  DATE NOT NULL,
    fecha_entrega   DATE NOT NULL,
    titulo_libro    VARCHAR(255) NOT NULL,
    autor_libro     VARCHAR(255),
    nombre_alumno   VARCHAR(255) NOT NULL,
    grado           VARCHAR(50),
    seccion         VARCHAR(50),
    estado_prestamo VARCHAR(50) DEFAULT 'sin devolver'
);

-- ------------------------------------------------------------
-- Tabla: devueltos
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS devueltos (
    id_devolucion    INT AUTO_INCREMENT PRIMARY KEY,
    id_prestamos     INT NOT NULL,
    fecha_devolucion DATE NOT NULL,
    titulo           VARCHAR(255),
    alumno           VARCHAR(255),
    grado            VARCHAR(50),
    seccion          VARCHAR(50),
    FOREIGN KEY (id_prestamos) REFERENCES prestamos(id_prestamos)
);
