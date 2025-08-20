# 2_Historial.py (MODIFICADO)
import streamlit as st
import sqlite3
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import navy, gray

# --- Definimos los ítems aquí también para que el PDF sepa qué mostrar ---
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


def get_db_connection():
    conn = sqlite3.connect('registros_auditoria.db')
    conn.row_factory = sqlite3.Row
    return conn


def generar_pdf_completo(row):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    styles = getSampleStyleSheet()

    # Estilo personalizado para las observaciones
    styles.add(ParagraphStyle(name='obs_style', parent=styles['Italic'], textColor=gray))

    # --- Título ---
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2.0, height - 50, "Reporte de Auditoría Diaria 5S")

    # --- Información General ---
    c.setFont("Helvetica-Bold", 12)
    c.drawString(72, height - 90, "Detalles de la Auditoría:")
    c.setFont("Helvetica", 11)
    y_position = height - 110

    details = [
        f"<b>ID de Registro:</b> {row['id']}",
        f"<b>Fecha:</b> {row['fecha']}",
        f"<b>Hora:</b> {row['hora']}",
        f"<b>Auditor:</b> {row['auditor']}",
        f"<b>Resultado General:</b> {row['resultado']}"
    ]
    for detail in details:
        p = Paragraph(detail, styles["Normal"])
        p.wrapOn(c, width - 144, height)
        p.drawOn(c, 72, y_position)
        y_position -= 18

    y_position -= 10
    c.line(72, y_position, width - 72, y_position)
    y_position -= 25

    # --- MODIFICACIÓN 1: Nueva sección para el Checklist ---
    c.setFont("Helvetica-Bold", 12)
    c.drawString(72, y_position, "Revisión de Ítems:")
    y_position -= 20

    for i, item_text in enumerate(items_auditoria.keys()):
        if y_position < 100:  # Salto de página si no hay espacio
            c.showPage()
            y_position = height - 50

        # Accedemos a los datos de la base de datos por su número de ítem
        respuesta = row[f'item{i + 1}_resp']
        observacion = row[f'item{i + 1}_obs']

        p_item = Paragraph(f"<b>{i + 1}. {item_text}:</b> {respuesta}", styles["Normal"])
        p_item.wrapOn(c, width - 144, height)
        p_item.drawOn(c, 72, y_position)
        y_position -= 18

        if observacion and observacion.strip():
            p_obs = Paragraph(f"<i>Observación:</i> {observacion}", styles['obs_style'])
            p_obs.wrapOn(c, width - 160, height)
            p_obs.drawOn(c, 88, y_position)
            y_position -= 18

        y_position -= 5

    y_position -= 10
    c.line(72, y_position, width - 72, y_position)
    y_position -= 25

    # --- Observaciones y Acciones Correctivas ---
    c.setFont("Helvetica-Bold", 12)
    c.drawString(72, y_position, "Observaciones y Acciones Correctivas:")
    y_position -= 20

    tiene_obs_generales = False
    for i in range(1, 6):
        obs = row[f'obs{i}']
        resp = row[f'resp{i}']
        if obs and obs.strip():
            tiene_obs_generales = True
            if y_position < 100:
                c.showPage()
                y_position = height - 50

            p_obs = Paragraph(f"<b>Observación General {i}:</b> {obs}", styles["Normal"])
            p_obs.wrapOn(c, width - 144, height)
            p_obs.drawOn(c, 72, y_position)
            y_position -= (p_obs.height + 5)

            p_resp = Paragraph(f"<b>Responsable:</b> {resp}", styles["Normal"])
            p_resp.wrapOn(c, width - 144, height)
            p_resp.drawOn(c, 88, y_position)
            y_position -= 25

    if not tiene_obs_generales:
        c.setFont("Helvetica-Oblique", 11)
        c.drawString(72, y_position, "No se registraron observaciones generales.")

    c.save()
    buffer.seek(0)
    return buffer


def mostrar_historial():
    st.title("Historial de Auditorías")
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM registros ORDER BY id DESC", conn)
    conn.close()

    if df.empty:
        st.info("No hay registros disponibles.")
        return

    records = df.to_dict('records')
    for row in records:
        col1, col2, col3, col4, col5 = st.columns([1, 2, 2, 2, 1])
        col1.write(row["id"])
        col2.write(row["fecha"])
        col3.write(row["hora"])
        col4.write(row["auditor"])
        pdf_buffer = generar_pdf_completo(row)
        col5.download_button(
            label="📄 Ver PDF",
            data=pdf_buffer,
            file_name=f"auditoria_{row['id']}.pdf",
            mime="application/pdf",
            key=f"pdf_{row['id']}"
        )


mostrar_historial()