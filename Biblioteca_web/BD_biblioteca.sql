-- ==========================
-- Base de Datos - Biblioteca
-- ==========================
CREATE DATABASE IF NOT EXISTS biblioteca;
USE biblioteca;

-- ==============
-- Tabla usuarios
-- ==============
CREATE TABLE usuario (
	id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contraseña VARCHAR(100) NOT NULL,
    tipo ENUM('estudiante', 'personal academico', 'administrador') DEFAULT 'estudiante'
);
-- ============
-- Tabla libros
-- ============
CREATE TABLE libro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    categoria VARCHAR(50),
    disponible BOOLEAN DEFAULT TRUE,
    eliminado BOOLEAN DEFAULT FALSE
);
-- ==============
-- Tabla reservas
-- ==============
CREATE TABLE reserva (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_libro INT NOT NULL,
    fecha_reserva DATE NOT NULL,
    fecha_recogida DATE,
    estado ENUM('activa', 'cancelada', 'recogida') DEFAULT 'activa',
    FOREIGN KEY (id_usuario) REFERENCES usuario(id),
    FOREIGN KEY (id_libro) REFERENCES libro(id)
);
-- ========================
-- Inserción de estudiantes
-- ========================
INSERT INTO usuario (nombre, correo, contraseña, tipo)
VALUES ('Ana Pérez', 'anap@uni.edu', 'estudiante123', 'estudiante');

INSERT INTO usuario (nombre, correo, contraseña, tipo)
VALUES ('Jhon Moreno', 'jhonm@uni.edu', 'estudiante456', 'estudiante');

-- ===============================
-- Inserción de personal academico
-- ===============================
INSERT INTO usuario (nombre, correo, contraseña, tipo)
VALUES ('Carlos Ruiz', 'carlosr@uni.edu', 'prof123', 'personal academico');

INSERT INTO usuario (nombre, correo, contraseña, tipo)
VALUES ('María Escobar', 'mariae@uni.edu', 'prof456', 'personal academico');

-- ============================
-- Inserción de administradores
-- ============================
INSERT INTO usuario (nombre, correo, contraseña, tipo)
VALUES ('Roxana Diaz', 'roxanad@uni.edu', 'admin123', 'administrador');

-- ===================
-- Inserción de libros
-- ===================
INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('Cien años de soledad', 'Gabriel García Márquez', 'Novela', TRUE);

INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('El Principito', 'Antoine de Saint-Exupéry', 'Fábula', TRUE);

INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('1984', 'George Orwell', 'Distopía', TRUE);

INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('Rayuela', 'Julio Cortázar', 'Novela', TRUE);

INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('La palabra del mudo', 'Julio Ramón Ribeyro', 'Obra', TRUE);

INSERT INTO libro (titulo, autor, categoria, disponible)
VALUES ('La ciudad y los perros', 'Mario Vargas Llosa', 'Novela', TRUE); 

-- =========================
-- Vista de reservas activas
-- =========================
CREATE VIEW vista_reservas_activas AS
SELECT r.*, u.nombre AS nombre_usuario, l.titulo AS titulo_libro
FROM reserva r
JOIN usuario u ON r.id_usuario = u.id
JOIN libro l ON r.id_libro = l.id
WHERE r.estado = 'activa';

-- =========================
-- Vistas de tablas (prueba)
-- =========================
SELECT * FROM usuario;
SELECT * FROM libro;
SELECT * FROM vista_reservas_activas;

ALTER TABLE libro ADD eliminado BOOLEAN DEFAULT FALSE;
