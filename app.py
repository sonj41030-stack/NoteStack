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
@app.route('/')
def home():
    # Esto le dice a Flask que muestre tu archivo HTML
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)