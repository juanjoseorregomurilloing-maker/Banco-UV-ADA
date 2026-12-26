# crear_bd.py - crea banco.db con el esquema y los datos iniciales
# Se puede correr solo:  python db/crear_bd.py
import os
import random
import sqlite3

RUTA_POR_DEFECTO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "banco.db")

ESQUEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    documento INTEGER NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    telefono TEXT,
    correo TEXT
);

CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero TEXT NOT NULL UNIQUE,
    tipo TEXT NOT NULL CHECK (tipo IN ('AHORROS', 'CORRIENTE')),
    saldo REAL NOT NULL DEFAULT 0,
    cliente_id INTEGER NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

CREATE TABLE movimientos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cuenta_id INTEGER NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('DEPOSITO', 'RETIRO')),
    monto REAL NOT NULL,
    fecha TEXT NOT NULL,
    FOREIGN KEY (cuenta_id) REFERENCES cuentas(id) ON DELETE CASCADE
);
"""

NOMBRES = ["Juan", "Maria", "Carlos", "Laura", "Andres", "Camila", "Santiago", "Valentina",
           "Daniel", "Sofia", "Miguel", "Daniela", "Felipe", "Paula", "Sebastian", "Natalia",
           "Jorge", "Luisa", "David", "Ana", "Mateo", "Isabela", "Cristian", "Juliana"]
APELLIDOS = ["Garcia", "Rodriguez", "Martinez", "Lopez", "Gonzalez", "Perez", "Sanchez",
             "Ramirez", "Torres", "Florez", "Cardona", "Ospina", "Vargas", "Castro", "Rojas",
             "Mejia", "Aristizabal", "Zapata", "Betancourt", "Giraldo"]


def crear_bd(ruta=RUTA_POR_DEFECTO, cantidad=60):
    # si ya existia se borra y se arma de nuevo
    if os.path.exists(ruta):
        os.remove(ruta)

    random.seed(42)
    conn = sqlite3.connect(ruta)
    conn.executescript(ESQUEMA)

    documentos = random.sample(range(10000000, 1999999999), cantidad)
    for i, doc in enumerate(documentos, start=1):
        nombre = random.choice(NOMBRES)
        apellidos = random.choice(APELLIDOS) + " " + random.choice(APELLIDOS)
        telefono = "3" + str(random.randint(0, 2)) + str(random.randint(10000000, 99999999))
        correo = nombre.lower() + "." + apellidos.split()[0].lower() + str(i) + "@correo.com"
        cur = conn.execute(
            "INSERT INTO clientes (documento, nombre, apellidos, telefono, correo) VALUES (?, ?, ?, ?, ?)",
            (doc, nombre, apellidos, telefono, correo))
        cid = cur.lastrowid

        # cada cliente tiene una o dos cuentas
        for j in range(random.choice([1, 1, 2])):
            tipo = random.choice(["AHORROS", "CORRIENTE"])
            numero = tipo[:2] + "-" + str(100000 + cid * 10 + j)
            saldo = random.randint(50, 5000) * 1000
            conn.execute("INSERT INTO cuentas (numero, tipo, saldo, cliente_id) VALUES (?, ?, ?, ?)",
                         (numero, tipo, saldo, cid))

    conn.commit()
    conn.close()
    return ruta


if __name__ == "__main__":
    crear_bd()
    print("banco.db creada en", RUTA_POR_DEFECTO)
