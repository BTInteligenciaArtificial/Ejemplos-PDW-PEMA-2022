CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email, password) VALUES
('Juan Pérez', 'juan.perez@example.com', '1234'),
('María López', 'maria.lopez@example.com', '1234'),
('Carlos Gómez', 'carlos.gomez@example.com', '1234'),
('Ana Torres', 'ana.torres@example.com', '1234');
