from flask import Flask, render_template, request, send_file
from fpdf import FPDF
from datetime import datetime
import os

app = Flask(__name__)

INVOICE_FOLDER = 'invoices'
os.makedirs(INVOICE_FOLDER, exist_ok=True)

TARIFA_HORA = 3000

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    nombre = request.form['nombre']
    identidad = request.form['identidad']
    contacto = request.form['contacto']
    placa = request.form['placa']
    tipo = request.form['tipo']
    hora_entrada = request.form['hora_entrada']

    hora_salida = datetime.now()

    hora_entrada_dt = datetime.strptime(hora_entrada, '%Y-%m-%dT%H:%M')

    duracion = (hora_salida - hora_entrada_dt).total_seconds() / 3600
    duracion = max(duracion, 0.01)

    valor_pagar = round(duracion * TARIFA_HORA, 2)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Factura Parqueadero', 0, 1, 'C')

    pdf.set_font('Arial', '', 12)
    pdf.ln(10)
    pdf.cell(0, 10, f'Dueño: {nombre}', 0, 1)
    pdf.cell(0, 10, f'Identidad: {identidad}', 0, 1)
    pdf.cell(0, 10, f'Contacto: {contacto}', 0, 1)
    pdf.cell(0, 10, f'Placa: {placa}', 0, 1)
    pdf.cell(0, 10, f'Tipo Vehículo: {tipo}', 0, 1)
    pdf.cell(0, 10, f'Hora Entrada: {hora_entrada_dt.strftime("%Y-%m-%d %H:%M")}', 0, 1)
    pdf.cell(0, 10, f'Hora Salida: {hora_salida.strftime("%Y-%m-%d %H:%M")}', 0, 1)
    pdf.cell(0, 10, f'Tiempo Total (hrs): {duracion:.2f}', 0, 1)
    pdf.cell(0, 10, f'Valor a Pagar: ${valor_pagar}', 0, 1)

    filename = f'{INVOICE_FOLDER}/factura_{placa}_{datetime.now().strftime("%Y%m%d%H%M%S")}.pdf'
    pdf.output(filename)

    return send_file(filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
