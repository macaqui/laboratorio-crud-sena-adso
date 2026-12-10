"""
database.py - Módulo de conexión y operaciones CRUD con PostgreSQL
Laboratorio CRUD Inventario - SENA ADSO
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

def obtener_productos():
    """Retorna una lista de todos los productos."""
    conexion = obtener_conexion()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, descripcion, precio, cantidad FROM productos ORDER BY id;")
        productos = cursor.fetchall()
        return productos
    except Error as e:
        print(f"Error al obtener productos: {e}")
        return []
    finally:
        cursor.close()
        conexion.close()


def obtener_producto_por_id(producto_id):
    """Retorna un producto específico por su ID."""
    conexion = obtener_conexion()
    if conexion is None:
        return None
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, descripcion, precio, cantidad FROM productos WHERE id = %s;",
            (producto_id,)
        )
        producto = cursor.fetchone()
        return producto
    except Error as e:
        print(f"Error al obtener producto: {e}")
        return None
    finally:
        cursor.close()
        conexion.close()


def crear_producto(nombre, descripcion, precio, cantidad):
    """Inserta un nuevo producto en la base de datos. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            INSERT INTO productos (nombre, descripcion, precio, cantidad)
            VALUES (%s, %s, %s, %s);
            """,
            (nombre, descripcion, precio, cantidad)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al crear producto: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


def actualizar_producto(producto_id, nombre, descripcion, precio, cantidad):
    """Actualiza un producto existente. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            UPDATE productos
            SET nombre = %s, descripcion = %s, precio = %s, cantidad = %s
            WHERE id = %s;
            """,
            (nombre, descripcion, precio, cantidad, producto_id)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al actualizar producto: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()


def eliminar_producto(producto_id):
    """Elimina un producto por su ID. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = %s;", (producto_id,))
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al eliminar producto: {e}")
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

    print("\n=== Listado de productos ===")
    productos = obtener_productos()
    if productos:
        for p in productos:
            print(f"  ID: {p[0]} | {p[1]} | ${p[3]} | Cantidad: {p[4]}")
    else:
        print("  No hay productos o no se pudo consultar.")
