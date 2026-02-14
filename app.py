print("Welcome to the python world of programing!")

#funcion para procesar la tarea y su prioridad
def procesar_tarea(nombre_tarea, prioridad):
    #logica para añadir emojis segun la prioridad
    if prioridad == "alta":
        resultado = f"🚨 URGENTE:{nombre_tarea.upper()}"
    elif prioridad == "media":
        resultado = f"🟢 NORMAL {nombre_tarea.lower()}"
    else:
        resultado = f"☕BAJA {nombre_tarea.lower()}"

    return resultado

