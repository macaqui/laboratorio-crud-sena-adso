-- Esquema para el CRUD de Clientes (adaptación del laboratorio SENA ADSO)
-- Ejecutar conectado a la base de datos destino (por defecto inventario_db):
--   psql -U postgres -d inventario_db -f schema.sql

CREATE TABLE IF NOT EXISTS clientes (
    id         SERIAL PRIMARY KEY,
    nombre     VARCHAR(100) NOT NULL,
    documento  VARCHAR(30)  NOT NULL UNIQUE,
    correo     VARCHAR(120),
    telefono   VARCHAR(20),
    direccion  VARCHAR(150)
);

INSERT INTO clientes (nombre, documento, correo, telefono, direccion)
VALUES
('Ana Gómez',      'CC-1001', 'ana.gomez@example.com',      '3001112233', 'Calle 10 #5-20'),
('Carlos Pérez',   'CC-1002', 'carlos.perez@example.com',   '3002223344', 'Carrera 7 #45-10'),
('María Rodríguez','CC-1003', 'maria.rodriguez@example.com','3003334455', 'Av. 30 #12-55'),
('Luis Martínez',  'CC-1004', 'luis.martinez@example.com',  '3004445566', 'Calle 80 #20-15'),
('Sofía Herrera',  'CC-1005', 'sofia.herrera@example.com',  '3005556677', 'Carrera 15 #9-40')
ON CONFLICT (documento) DO NOTHING;
