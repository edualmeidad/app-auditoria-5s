# 1_Auditoria.py (MODIFICADO)
import streamlit as st
import datetime
import sqlite3
import pandas as pd

# ---- CONFIGURACIÓN DE PÁGINA ----
st.set_page_config(page_title="Auditoría Diaria 5S", layout="wide")


# ---- CONEXIÓN Y CREACIÓN DE BASE DE DATOS ----
def get_db_connection():
    try:
        return sqlite3.connect('registros_auditoria.db')
    except Exception as e:
        st.error(f"Error al conectar con la base de datos: {e}")
        return None


# MODIFICACIÓN 1: Añadir columnas para cada ítem del checklist
def init_db():
    conn = get_db_connection()
    if conn:
        c = conn.cursor()
        c.execute('''
                  CREATE TABLE IF NOT EXISTS registros
                  (
                      id
                      INTEGER
                      PRIMARY
                      KEY
                      AUTOINCREMENT,
                      fecha
                      DATE,
                      auditor
                      TEXT,
                      hora
                      TIME,
                      resultado
                      TEXT,

                      item1_resp
                      TEXT,
                      item1_obs
                      TEXT,
                      item2_resp
                      TEXT,
                      item2_obs
                      TEXT,
                      item3_resp
                      TEXT,
                      item3_obs
                      TEXT,
                      item4_resp
                      TEXT,
                      item4_obs
                      TEXT,
                      item5_resp
                      TEXT,
                      item5_obs
                      TEXT,
                      item6_resp
                      TEXT,
                      item6_obs
                      TEXT,
                      item7_resp
                      TEXT,
                      item7_obs
                      TEXT,
                      item8_resp
                      TEXT,
                      item8_obs
                      TEXT,

                      obs1
                      TEXT,
                      resp1
                      TEXT,
                      obs2
                      TEXT,
                      resp2
                      TEXT,
                      obs3
                      TEXT,
                      resp3
                      TEXT,
                      obs4
                      TEXT,
                      resp4
                      TEXT,
                      obs5
                      TEXT,
                      resp5
                      TEXT
                  )
                  ''')
        conn.commit()
        conn.close()


# ---- LISTAS DE OPCIONES ----
# (Las listas de auditores, items, etc. no cambian, las omito por brevedad)
auditores = ["Seleccionar...", "Marco Almeida", "Ariana Reyes", "María Mercedes Jaramillo", "Fernando Altamirano",
             "Rogger Altamirano", "Washington Quijije", "Luis Quiñónez"]
items_auditoria = {
    "Limpieza de productos perchados": "Sin polvo, bien alineados, etiquetas visibles",
    "Limpieza de racks y estanterías": "Sin polvo ni residuos, bien organizados",
    "Pasillos libres y limpios": "Sin obstrucciones, sin residuos en el suelo",
    "Palets en buen estado": "Sin daños, palets rotos retirados",
    "Productos correctamente etiquetados": "Etiquetas legibles, sin daños",
    "Productos bien ubicados": "Dentro del área asignada, no fuera de línea amarilla",
    "Basura y residuos gestionados": "Sin basura visible, tachos disponibles y vacíos",
    "EPP ubicados en sus lugares asignados": "Todos los EPP en buen estado y ubicados en los espacios asignados"
}
opciones_resultado = {
    "Aprobado": "Limpieza y orden adecuados. Sin observaciones graves.",
    "Con observaciones leves": "Cumple, pero hay aspectos a mejorar. Requiere seguimiento.",
    "No aprobado": "Incumplimientos importantes. Requiere acción inmediata."
}
responsables = [
    "Seleccionar...",
    "Garcia Talledo Jairon Jacinto", "Bernita Villavicencio Henry Santiago", "Marquez Posligua Jonathan Joel",
    "Zavala Zamora Fernando Antonio", "Gamboa Muñiz Jonnathan Michael", "Reyes Farias Eduardo Alejandro",
    "Garcia Gilces Stalin David", "Blanc Bone Walther Jairo", "Cisneros Viteri Jose Amable",
    "Villafuerte Loor Sergio Gabriel", "Bohorquez De La A Alex Ricardo", "Castro Salvatierra Roberto Estuardo",
    "Zambrano Zambrano Kleber Joffre", "Villegas Chiang Christian Jefferson", "Quishpe Aulla Wilmer Gustavo",
    "Cruz Guaman Renzo Fabricio", "Santos Choez Oscar Gonzalo", "Menoscal Jordan Juan Carlos",
    "Zambrano Reyes Wilmer Elian", "Espinoza Acosta Miguel Eduardo", "Conforme Quinto Roberto Carlos",
    "Morales Chicaiza Eduardo Patricio", "Ordoñez Gaibor Ivan Edimburgo", "Calderon Sacon Jorge Luis",
    "Leon Cedeño Washington Rufino", "Lino Sancan Julio Alberto", "Panchana Villamar Ruben Meliton",
    "Potes Moran Gustavo Patricio", "Solorzano Casanova Jose Eudaldo", "Avila Romero Victor Fabian",
    "Montalvan Toala Arturo Sebastian", "Blacio Limones Julio Steven", "Villala Moran Jordy Adrian",
    "Arriaga Bajaña Kevin Agustin", "Pilligua Merchan John Henry", "Baque Quimis Lidinson Jean",
    "Laz Pincay Luis Fernando"
]

# ---- INICIALIZACIÓN DE LA APP ----
init_db()
if 'observaciones' not in st.session_state:
    st.session_state['observaciones'] = [{'obs': '', 'resp': 'Seleccionar...'}]

# ---- TÍTULO Y FORMULARIO ----
st.title("AUDITORÍA DIARIA 5S")

with st.form("formulario_auditoria"):
    st.subheader("Detalles de la auditoría")
    col1, col2, col3 = st.columns(3)
    with col1:
        fecha = st.date_input("Fecha:", value=datetime.date.today())
    with col2:
        auditor = st.selectbox("Auditor:", auditores)
    with col3:
        hora = st.time_input("Hora de auditoría:", value=datetime.datetime.now().time())

    st.markdown("---")
    st.subheader("Ítems a Revisar")

    # Guardaremos las respuestas del checklist en un diccionario
    respuestas_checklist = {}
    for i, (item, desc) in enumerate(items_auditoria.items()):
        st.markdown(f"**{i + 1}. {item}**")
        st.caption(desc)
        col1, col2 = st.columns([1, 3])
        # Usamos st.session_state para acceder a los valores al guardar
        respuestas_checklist[f"cumple_{i}"] = col1.selectbox("Cumple:", ["Seleccionar", "Sí", "No"], key=f"cumple_{i}")
        respuestas_checklist[f"obs_{i}"] = col2.text_input("Observación específica:", key=f"obs_{i}")
        st.markdown("---")

    st.subheader("Resultado de la auditoría")
    resultado = st.selectbox("Resultado:", list(opciones_resultado.keys()))
    st.write(opciones_resultado[resultado])

    st.markdown("---")
    st.subheader("Observaciones o acciones correctivas necesarias")
    for i, obs in enumerate(st.session_state['observaciones']):
        col_obs, col_resp = st.columns(2)
        with col_obs:
            st.session_state['observaciones'][i]['obs'] = st.text_area("Observación:", value=obs['obs'],
                                                                       key=f"obs_final_{i}")
        with col_resp:
            st.session_state['observaciones'][i]['resp'] = st.selectbox("Responsable:", responsables,
                                                                        index=responsables.index(obs['resp']),
                                                                        key=f"resp_final_{i}")

    col_btn1, col_btn2 = st.columns(2)
    agregar = col_btn1.form_submit_button("Agregar más observaciones")
    guardar = col_btn2.form_submit_button("Guardar registro")

if agregar:
    if len(st.session_state['observaciones']) < 5:
        st.session_state['observaciones'].append({'obs': '', 'resp': 'Seleccionar...'})
        st.rerun()
    else:
        st.warning("Solo se permiten hasta 5 observaciones.")

if guardar:
    # MODIFICACIÓN 2: Recopilar TODOS los datos, incluyendo el checklist
    datos = [
        fecha,
        auditor,
        hora.strftime('%H:%M:%S'),
        resultado
    ]

    # Añadir las respuestas del checklist
    for i in range(len(items_auditoria)):
        datos.append(st.session_state[f"cumple_{i}"])
        datos.append(st.session_state[f"obs_{i}"])

    # Añadir observaciones generales
    for i in range(5):
        if i < len(st.session_state['observaciones']):
            datos.append(st.session_state['observaciones'][i]['obs'])
            datos.append(st.session_state['observaciones'][i]['resp'])
        else:
            datos.extend(['', ''])

    try:
        conn = get_db_connection()
        c = conn.cursor()
        # MODIFICACIÓN 3: Actualizar la sentencia INSERT para incluir todos los campos
        c.execute(f'''
            INSERT INTO registros (
                fecha, auditor, hora, resultado,
                item1_resp, item1_obs, item2_resp, item2_obs, item3_resp, item3_obs,
                item4_resp, item4_obs, item5_resp, item5_obs, item6_resp, item6_obs,
                item7_resp, item7_obs, item8_resp, item8_obs,
                obs1, resp1, obs2, resp2, obs3, resp3, obs4, resp4, obs5, resp5
            ) VALUES ({",".join(["?"] * 30)})
        ''', tuple(datos))
        conn.commit()
        conn.close()
        st.success("¡Registro guardado con éxito!")
        st.session_state['observaciones'] = [{'obs': '', 'resp': 'Seleccionar...'}]
    except Exception as e:
        st.error(f"Error al guardar en la base de datos: {e}")