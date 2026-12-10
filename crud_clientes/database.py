"""
database.py - Módulo de conexión y operaciones CRUD con PostgreSQL
CRUD de Clientes - Adaptación del laboratorio SENA ADSO
"""

import psycopg2
from psycopg2 import sql, Error


# ============================================================
# CONFIGURACIÓN DE CONEXIÓN
# ============================================================
# Modifica estos valores según tu entorno local de PostgreSQL
DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "inventario_db",
    "user": "postgres",
    "password": "tu_contraseña_aqui"   # Cambia por tu contraseña real
}


def obtener_conexion():
    """Crea y retorna una conexión a la base de datos PostgreSQL."""
    try:
        conexion = psycopg2.connect(**DB_CONFIG)
        return conexion
    except Error as e:
        print(f"Error al conectar a PostgreSQL: {e}")
        return None


# ============================================================
# OPERACIONES CRUD
# ============================================================

def obtener_clientes():
    """Retorna una lista de todos los clientes."""
    conexion = obtener_conexion()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, documento, correo, telefono, direccion FROM clientes ORDER BY id;")
        clientes = cursor.fetchall()
        return clientes
    except Error as e:
        print(f"Error al obtener clientes: {e}")
        return []
    finally:
        cursor.close()
        conexion.close()


def obtener_cliente_por_id(cliente_id):
    """Retorna un cliente específico por su ID."""
    conexion = obtener_conexion()
    if conexion is None:
        return None
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, documento, correo, telefono, direccion FROM clientes WHERE id = %s;",
            (cliente_id,)
        )
        cliente = cursor.fetchone()
        return cliente
    except Error as e:
        print(f"Error al obtener cliente: {e}")
        return None
    finally:
        cursor.close()
        conexion.close()


def crear_cliente(nombre, documento, correo, telefono, direccion):
    """Inserta un nuevo cliente. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            INSERT INTO clientes (nombre, documento, correo, telefono, direccion)
            VALUES (%s, %s, %s, %s, %s);
            """,
            (nombre, documento, correo, telefono, direccion)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al crear cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


def actualizar_cliente(cliente_id, nombre, documento, correo, telefono, direccion):
    """Actualiza un cliente existente. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            UPDATE clientes
            SET nombre = %s, documento = %s, correo = %s, telefono = %s, direccion = %s
            WHERE id = %s;
            """,
            (nombre, documento, correo, telefono, direccion, cliente_id)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al actualizar cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


def eliminar_cliente(cliente_id):
    """Elimina un cliente por su ID. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = %s;", (cliente_id,))
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al eliminar cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


# ============================================================
# PRUEBA RÁPIDA (se ejecuta solo si corres este archivo directamente)
# ============================================================
if __name__ == "__main__":
    print("=== Prueba de conexión ===")
    conn = obtener_conexion()
    if conn:
        print("Conexión exitosa a la base de datos.")
        conn.close()
    else:
        print("No se pudo conectar. Revisa DB_CONFIG.")

    print("\n=== Listado de clientes ===")
    clientes = obtener_clientes()
    if clientes:
        for c in clientes:
            print(f"  ID: {c[0]} | {c[1]} | {c[2]} | {c[3]}")
    else:
        print("  No hay clientes o no se pudo consultar.")
