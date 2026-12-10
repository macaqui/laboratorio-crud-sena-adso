"""
app.py - Aplicación CRUD de Clientes con Streamlit
Adaptación del Laboratorio CRUD Inventario - SENA ADSO

Ejecutar con: streamlit run app.py
"""

import streamlit as st
from database import (
    obtener_clientes,
    obtener_cliente_por_id,
    crear_cliente,
    actualizar_cliente,
    eliminar_cliente,
)


# ============================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Clientes CRUD",
    page_icon=":busts_in_silhouette:",
    layout="wide",
)

st.title("Sistema de Clientes - CRUD")
st.markdown("**SENA ADSO** — Streamlit + PostgreSQL (adaptación del laboratorio de inventario)")
st.divider()


# ============================================================
# MENÚ LATERAL (SIDEBAR)
# ============================================================
menu = st.sidebar.radio(
    "Seleccione una operación:",
    ["Listar clientes", "Crear cliente", "Actualizar cliente", "Eliminar cliente"],
)


# ============================================================
# VISTA 1: LISTAR CLIENTES (READ)
# ============================================================
if menu == "Listar clientes":
    st.header("Listado de Clientes")

    clientes = obtener_clientes()

    if clientes:
        st.table(
            [
                {
                    "ID": c[0],
                    "Nombre": c[1],
                    "Documento": c[2],
                    "Correo": c[3] if c[3] else "—",
                    "Teléfono": c[4] if c[4] else "—",
                    "Dirección": c[5] if c[5] else "—",
                }
                for c in clientes
            ]
        )
        st.info(f"Total de clientes registrados: {len(clientes)}")
    else:
        st.warning("No hay clientes registrados en la base de datos.")


# ============================================================
# VISTA 2: CREAR CLIENTE (CREATE)
# ============================================================
elif menu == "Crear cliente":
    st.header("Registrar Nuevo Cliente")

    with st.form("form_crear", clear_on_submit=True):
        nombre = st.text_input("Nombre completo *", max_chars=100)
        documento = st.text_input("Documento (único) *", max_chars=30)
        correo = st.text_input("Correo electrónico", max_chars=120)
        telefono = st.text_input("Teléfono", max_chars=20)
        direccion = st.text_input("Dirección", max_chars=150)

        enviado = st.form_submit_button("Guardar cliente")

        if enviado:
            if not nombre.strip() or not documento.strip():
                st.error("El nombre y el documento son obligatorios.")
            else:
                exito = crear_cliente(
                    nombre.strip(), documento.strip(), correo.strip(), telefono.strip(), direccion.strip()
                )
                if exito:
                    st.success(f"Cliente '{nombre}' registrado exitosamente.")
                else:
                    st.error(
                        "Error al guardar el cliente. Revisa la conexión o que el documento no esté duplicado."
                    )


# ============================================================
# VISTA 3: ACTUALIZAR CLIENTE (UPDATE)
# ============================================================
elif menu == "Actualizar cliente":
    st.header("Actualizar Cliente Existente")

    clientes = obtener_clientes()

    if not clientes:
        st.warning("No hay clientes para actualizar.")
    else:
        opciones = {f"{c[0]} — {c[1]} ({c[2]})": c[0] for c in clientes}
        seleccion = st.selectbox("Seleccione el cliente a actualizar:", list(opciones.keys()))
        cliente_id = opciones[seleccion]

        cliente = obtener_cliente_por_id(cliente_id)

        if cliente:
            with st.form("form_actualizar"):
                nombre = st.text_input("Nombre completo", value=cliente[1], max_chars=100)
                documento = st.text_input("Documento", value=cliente[2], max_chars=30)
                correo = st.text_input("Correo", value=cliente[3] if cliente[3] else "", max_chars=120)
                telefono = st.text_input("Teléfono", value=cliente[4] if cliente[4] else "", max_chars=20)
                direccion = st.text_input("Dirección", value=cliente[5] if cliente[5] else "", max_chars=150)

                enviado = st.form_submit_button("Actualizar cliente")

                if enviado:
                    if not nombre.strip() or not documento.strip():
                        st.error("El nombre y el documento son obligatorios.")
                    else:
                        exito = actualizar_cliente(
                            cliente_id,
                            nombre.strip(),
                            documento.strip(),
                            correo.strip(),
                            telefono.strip(),
                            direccion.strip(),
                        )
                        if exito:
                            st.success(f"Cliente ID {cliente_id} actualizado exitosamente.")
                        else:
                            st.error("Error al actualizar. Revisa la conexión o el documento duplicado.")


# ============================================================
# VISTA 4: ELIMINAR CLIENTE (DELETE)
# ============================================================
elif menu == "Eliminar cliente":
    st.header("Eliminar Cliente")

    clientes = obtener_clientes()

    if not clientes:
        st.warning("No hay clientes para eliminar.")
    else:
        opciones = {f"{c[0]} — {c[1]} ({c[2]})": c[0] for c in clientes}
        seleccion = st.selectbox("Seleccione el cliente a eliminar:", list(opciones.keys()))
        cliente_id = opciones[seleccion]

        cliente = obtener_cliente_por_id(cliente_id)
        if cliente:
            st.markdown(
                f"""
            **Cliente a eliminar:**
            - **Nombre:** {cliente[1]}
            - **Documento:** {cliente[2]}
            - **Correo:** {cliente[3] if cliente[3] else '—'}
            - **Teléfono:** {cliente[4] if cliente[4] else '—'}
            - **Dirección:** {cliente[5] if cliente[5] else '—'}
            """
            )

            st.warning("Esta acción no se puede deshacer.")

            if st.button("Confirmar eliminación"):
                exito = eliminar_cliente(cliente_id)
                if exito:
                    st.success(f"Cliente ID {cliente_id} eliminado exitosamente.")
                    st.rerun()
                else:
                    st.error("Error al eliminar. Revisa la conexión a la base de datos.")


# ============================================================
# PIE DE PÁGINA
# ============================================================
st.sidebar.divider()
st.sidebar.caption("CRUD Clientes — SENA ADSO 2024 (adaptación)")
