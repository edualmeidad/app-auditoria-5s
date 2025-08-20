# main.py
import streamlit as st
import os
import importlib.util

st.set_page_config(
    page_title="Auditoría Diaria 5S",
    page_icon="✅",
    layout="centered"
)

st.title("Bienvenido a la App de Auditoría Diaria 5S")
st.write("Selecciona una página desde el menú lateral para comenzar")

# Mostrar el menú lateral con las páginas disponibles
def cargar_paginas():
    rutas = {
        "Auditoría": "1_Auditoria.py",
        "Historial": "2_Historial.py"
    }

    opcion = st.sidebar.selectbox("Ir a página:", list(rutas.keys()))
    archivo = rutas[opcion]

    ruta_completa = os.path.join(os.path.dirname(__file__), archivo)
    spec = importlib.util.spec_from_file_location("modulo_pagina", ruta_completa)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)

cargar_paginas()
