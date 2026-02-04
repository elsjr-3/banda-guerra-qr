from flask import Flask, render_template_string, request
import qrcode
import io
import base64

app = Flask(__name__)

# Tu base de datos (puedes seguir agregando alumnos aquí)
ALUMNOS = {
    "22160247": "Serrano Cruz Luis Fernandolin",
    "22161056": "Fernandez Crisanto Luis Gael",
    "22161004": "Aquino Cruz Gad Jafet",
    "22160847": "Reyes Palacios Ximena Sarahi",
    "22160279": "Aquino Díaz Edwin Gacel",
    "22160724": "Curiel Hernandez Biaani Sheccid",
    # Agrega los demás de la lista que te pasé...
}

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Banda de Guerra - QR</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; background-color: #f4f4f9; padding: 20px; }
        .card { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); display: inline-block; max-width: 90%; }
        h2 { color: #2c3e50; }
        input { padding: 12px; width: 80%; border: 1px solid #ddd; border-radius: 5px; margin-bottom: 10px; }
        button { padding: 12px 25px; background: #e74c3c; color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; }
        .result { margin-top: 25px; border-top: 2px solid #eee; pt: 20px; }
        img { margin-top: 15px; border: 5px solid #fff; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <div class="card">
        <h2>Generador de QR - Banda de Guerra</h2>
        <form method="POST">
            <input type="text" name="num_control" placeholder="Número de Control" required>
            <br>
            <button type="submit">GENERAR MI QR</button>
        </form>

        {% if nombre %}
        <div class="result">
            <h3>¡Hola, {{ nombre }}!</h3>
            <img src="data:image/png;base64,{{ qr_code }}" alt="QR">
            <p>Guarda esta imagen para tu asistencia.</p>
        </div>
        {% elif error %}
        <p style="color: red;">{{ error }}</p>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    nombre = None
    qr_base64 = None
    error = None
    
    if request.method == 'POST':
        num_control = request.form.get('num_control')
        if num_control in ALUMNOS:
            nombre = ALUMNOS[num_control]
            # Generar QR
            img = qrcode.make(num_control)
            buf = io.BytesIO()
            img.save(buf)
            qr_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
        else:
            error = "Número de control no registrado."
            
    return render_template_string(HTML_TEMPLATE, nombre=nombre, qr_code=qr_base64, error=error)

if __name__ == '__main__':
    app.run(debug=True)