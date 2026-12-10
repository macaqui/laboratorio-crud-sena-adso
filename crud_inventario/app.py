"""
app.py - Aplicación CRUD de Inventario con Streamlit
Laboratorio CRUD Inventario - SENA ADSO

Ejecutar con: streamlit run app.py
"""

import streamlit as st
from database import (
    obtener_productos,
    obtener_producto_por_id,
    crear_producto,
    actualizar_producto,
    eliminar_producto,
)


# ============================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Inventario CRUD",
    page_icon=":package:",
    layout="wide",
)

st.title("Sistema de Inventario - CRUD")
st.markdown("**Laboratorio SENA ADSO** — Streamlit + PostgreSQL")
st.divider()


# ============================================================
# MENÚ LATERAL (SIDEBAR)
# ============================================================
menu = st.sidebar.radio(
    "Seleccione una operación:",
    ["Listar productos", "Crear producto", "Actualizar producto", "Eliminar producto"],
)


# ============================================================
# VISTA 1: LISTAR PRODUCTOS (READ)
# ============================================================
if menu == "Listar productos":
    st.header("Listado de Productos")

    productos = obtener_productos()

    if productos:
        st.table(
            [
                {
                    "ID": p[0],
                    "Nombre": p[1],
                    "Descripción": p[2] if p[2] else "—",
                    "Precio": f"${p[3]:,.2f}",
                    "Cantidad": p[4],
                }
                for p in productos
            ]
        )
        st.info(f"Total de productos registrados: {len(productos)}")
    else:
        st.warning("No hay productos registrados en la base de datos.")


# ============================================================
# VISTA 2: CREAR PRODUCTO (CREATE)
# ============================================================
elif menu == "Crear producto":
    st.header("Registrar Nuevo Producto")

    with st.form("form_crear", clear_on_submit=True):
        nombre = st.text_input("Nombre del producto *", max_chars=100)
        descripcion = st.text_area("Descripción (opcional)", max_chars=500)
        precio = st.number_input("Precio unitario *", min_value=0.01, step=0.01, format="%.2f")
        cantidad = st.number_input("Cantidad en inventario *", min_value=0, step=1)

        enviado = st.form_submit_button("Guardar producto")

        if enviado:
            if not nombre.strip():
                st.error("El nombre del producto es obligatorio.")
            else:
                exito = crear_producto(nombre.strip(), descripcion.strip(), precio, cantidad)
                if exito:
                    st.success(f"Producto '{nombre}' registrado exitosamente.")
                else:
                    st.error("Error al guardar el producto. Revisa la conexión a la base de datos.")


# ============================================================
# VISTA 3: ACTUALIZAR PRODUCTO (UPDATE)
# ============================================================
elif menu == "Actualizar producto":
    st.header("Actualizar Producto Existente")

    productos = obtener_productos()

    if not productos:
        st.warning("No hay productos para actualizar.")
    else:
        opciones = {f"{p[0]} — {p[1]}": p[0] for p in productos}
        seleccion = st.selectbox("Seleccione el producto a actualizar:", list(opciones.keys()))
        producto_id = opciones[seleccion]

        producto = obtener_producto_por_id(producto_id)

        if producto:
            with st.form("form_actualizar"):
                nombre = st.text_input("Nombre", value=producto[1], max_chars=100)
                descripcion = st.text_area("Descripción", value=producto[2] if producto[2] else "")
                precio = st.number_input(
                    "Precio", value=float(producto[3]), min_value=0.01, step=0.01, format="%.2f"
                )
                cantidad = st.number_input("Cantidad", value=int(producto[4]), min_value=0, step=1)

                enviado = st.form_submit_button("Actualizar producto")

                if enviado:
                    if not nombre.strip():
                        st.error("El nombre del producto es obligatorio.")
                    else:
                        exito = actualizar_producto(
                            producto_id, nombre.strip(), descripcion.strip(), precio, cantidad
                        )
                        if exito:
                            st.success(f"Producto ID {producto_id} actualizado exitosamente.")
                        else:
                            st.error("Error al actualizar. Revisa la conexión a la base de datos.")


# ============================================================
# VISTA 4: ELIMINAR PRODUCTO (DELETE)
# ============================================================
elif menu == "Eliminar producto":
    st.header("Eliminar Producto")

    productos = obtener_productos()

    if not productos:
        st.warning("No hay productos para eliminar.")
    else:
        opciones = {f"{p[0]} — {p[1]} (Cantidad: {p[4]})": p[0] for p in productos}
        seleccion = st.selectbox("Seleccione el producto a eliminar:", list(opciones.keys()))
        producto_id = opciones[seleccion]

        producto = obtener_producto_por_id(producto_id)
        if producto:
            st.markdown(
                f"""
            **Producto a eliminar:**
            - **Nombre:** {producto[1]}
            - **Descripción:** {producto[2] if producto[2] else '—'}
            - **Precio:** ${producto[3]:,.2f}
            - **Cantidad:** {producto[4]}
            """
            )

            st.warning("Esta acción no se puede deshacer.")

            if st.button("Confirmar eliminación"):
                exito = eliminar_producto(producto_id)
                if exito:
                    st.success(f"Producto ID {producto_id} eliminado exitosamente.")
                    st.rerun()
                else:
                    st.error("Error al eliminar. Revisa la conexión a la base de datos.")


# ============================================================
# PIE DE PÁGINA
# ============================================================
st.sidebar.divider()
st.sidebar.caption("Laboratorio CRUD — SENA ADSO 2024")
