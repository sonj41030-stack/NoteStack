from flask import Flask, render_template, request

app = Flask(__name__)

# Tu lógica de negocio (Cerebro)
def procesar_tarea(nombre_tarea, prioridad):
    if prioridad == "alta":
        return f"🚨 URGENTE: {nombre_tarea.upper()}"
    elif prioridad == "media":
        return f"🟢 NORMAL: {nombre_tarea}"
    else:
        return f"☕ BAJA: {nombre_tarea.lower()}"

# La "Ruta" principal (El puente)
@app.route('/', methods=['GET', 'POST'])

def home():
    resultado = None
    if request.method == 'POST':
        nombre = request.form.get['tarea']
        prioridad = request.form.get('prioridad')
        resultado = procesar_tarea(nombre, prioridad)
        return render_template('index.html', resultado=resultado)
    
    # Esto le dice a Flask que muestre tu archivo HTML
    return render_template('index.html',resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)