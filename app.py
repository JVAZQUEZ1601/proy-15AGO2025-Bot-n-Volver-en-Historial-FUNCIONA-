from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import os
from io import BytesIO

# Intentar importar librerías opcionales
try:
    import pandas as pd
except ImportError:
    pd = None

try:
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
    from reportlab.lib import colors
except ImportError:
    SimpleDocTemplate = None

app = Flask(__name__)

# ---------- FUNCIONES BASE DE DATOS ----------
def get_connection():
    conn = sqlite3.connect("database.db")
    return conn

def get_atms():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, ip, modelo, software, usuario, fecha_alta FROM atms")
    rows = c.fetchall()
    conn.close()
    return rows

# ---------- RUTAS ----------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/index-abm")
def index_abm():
    atms = get_atms()
    return render_template("index-abm.html", atms=atms)

@app.route("/download_excel")
def download_excel():
    if pd is None:
        return "pandas no está instalado en el servidor.", 500

    atms = get_atms()
    df = pd.DataFrame(atms, columns=["ID", "IP", "Modelo", "Software", "Usuario", "Fecha Alta"])
    output = BytesIO()
    df.to_excel(output, index=False, engine="openpyxl")
    output.seek(0)
    return send_file(output, download_name="atms.xlsx", as_attachment=True)

@app.route("/download_pdf")
def download_pdf():
    if SimpleDocTemplate is None:
        return "reportlab no está instalado en el servidor.", 500

    atms = get_atms()
    output = BytesIO()
    doc = SimpleDocTemplate(output)
    data = [["ID", "IP", "Modelo", "Software", "Usuario", "Fecha Alta"]] + atms
    table = Table(data)
    style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.gray),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ])
    table.setStyle(style)
    doc.build([table])
    output.seek(0)
    return send_file(output, download_name="atms.pdf", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)

