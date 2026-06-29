import tkinter as tk
from tkinter import messagebox
import json
import random

#variable donde guardara nombre de usuario
nombre_jugador = ""
preguntas_seleccionadas = []
indice_pregunta = 0
puntaje = 0
aciertos = 0
fallos = 0
variables_checkbox = []

def iniciar_juego():
    global nombre_jugador, preguntas_seleccionadas
    nombre_jugador = entry.get()

    try:
        with open("preguntas.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontro el archivo preguntas.json")
        return
    except json.JSONDecodeError:
        messagebox.showerror("Error", "El archivo JSON tiene un formato invalido")
        return

    if len(datos) < 5:
        messagebox.showerror("Error", "Se necesitan al menos 5 preguntas en el archivo")
        return

    preguntas_seleccionadas = random.sample(datos, 5)

    label.destroy()
    entry.destroy()
    boton.destroy()

    mostrar_pregunta()


def mostrar_pregunta():
    global variables_checkbox
    variables_checkbox = []

    pregunta_actual = preguntas_seleccionadas[indice_pregunta]

    label_pregunta = tk.Label(ventana, text=pregunta_actual["pregunta"], font=("Times New Roman", 12), fg="#0a0a0a")
    label_pregunta.grid(row=0, column=0, columnspan=2)

    label_estado = tk.Label(ventana, text=f"Pregunta {indice_pregunta + 1} de 5 | Puntaje: {puntaje}")
    label_estado.grid(row=5, column=0, columnspan=2)

    fila = 1
    columna = 0
    for opcion in pregunta_actual["opciones"]:
        variable = tk.IntVar()
        check = tk.Checkbutton(ventana, text=opcion, variable=variable)
        check.grid(row=fila, column=columna)
        variables_checkbox.append(variable)
        columna += 1
        if columna > 1:
            columna = 0
            fila += 1

    boton_validar = tk.Button(ventana, text="Validar", command=validar_respuesta)
    boton_validar.grid(row=6, column=0, columnspan=2)


def validar_respuesta():
    global puntaje, indice_pregunta, aciertos, fallos

    pregunta_actual = preguntas_seleccionadas[indice_pregunta]

    seleccionadas = []
    for i in range(len(variables_checkbox)):
        if variables_checkbox[i].get() == 1:
            seleccionadas.append(i)

    if sorted(seleccionadas) == sorted(pregunta_actual["correctas"]):
        puntaje += 15
        aciertos += 1
    else:
        puntaje -= 5
        fallos += 1

    indice_pregunta += 1

    if indice_pregunta < 5:
        for widget in ventana.winfo_children():
            widget.destroy()
        mostrar_pregunta()
    else:
        for widget in ventana.winfo_children():
            widget.destroy()
        mostrar_resultados()


def mostrar_resultados():
    label_resultado = tk.Label(
        ventana,
        text=f"Juego terminado, {nombre_jugador}\n\nPuntaje final: {puntaje}\nAciertos: {aciertos}\nFallos: {fallos}",
        font=("Times New Roman", 12),
        fg="#0a0a0a"
    )
    label_resultado.pack(pady=20)

    messagebox.showinfo("Resultados", f"Puntaje final: {puntaje}\nAciertos: {aciertos}\nFallos: {fallos}")


ventana = tk.Tk()
ventana.title("Quiz Biologia Celular")
ventana.geometry("450x300")

#crear label
label = tk.Label(ventana, text="Ingresa tu nombre")
label.pack()

entry = tk.Entry(ventana)
entry.pack()

boton = tk.Button(ventana, text="Iniciar Quiz", command=iniciar_juego)
boton.pack()

ventana.mainloop()