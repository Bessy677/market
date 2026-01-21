import streamlit as st
import pandas as pd

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal"]
    )


def calcular_subtotal(producto, precio, cantidad):
    subtotal = precio * cantidad
    return {
        "Producto": producto,
        "Precio": precio,
        "Cantidad": cantidad,
        "Subtotal": subtotal
    }


st.title("SUPERMERCADO EL MÁS BARATO")


producto = st.text_input("Nombre del producto")
precio = st.number_input("Precio", min_value=0.0, step=0.5)
cantidad = st.number_input("Cantidad", min_value=1, step=1)


if st.button(" Agregar"):
    if producto.strip() == "":
        st.warning(" Ingrese el nombre del producto")
    else:
        nueva_fila = calcular_subtotal(producto, precio, cantidad)
        st.session_state.table_data = pd.concat(
            [st.session_state.table_data, pd.DataFrame([nueva_fila])],
            ignore_index=True
        )
        st.success(" Producto agregado correctamente")


st.subheader(" Productos agregados")
st.dataframe(st.session_state.table_data, use_container_width=True)


impuesto = st.selectbox(
    "Seleccione el impuesto",
    options=[0.15, 0.18],
    format_func=lambda x: f"{int(x*100)}%"
)


if st.button(" Calcular total"):
    if st.session_state.table_data.empty:
        st.warning(" No hay productos agregados")
    else:
        subtotal = st.session_state.table_data["Subtotal"].sum()
        impuesto_monto = subtotal * impuesto
        total = subtotal + impuesto_monto

        st.subheader(f" Subtotal: L {subtotal:.2f}")
        st.subheader(f" Impuesto ({int(impuesto*100)}%): L {impuesto_monto:.2f}")
        st.subheader(f"Total a pagar: L {total:.2f}")

