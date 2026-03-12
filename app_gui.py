# Importamos la librería Tkinter para crear la interfaz gráfica
import tkinter as tk
from tkinter import messagebox

# ==============================
# CREACIÓN DE LA VENTANA PRINCIPAL
# ==============================

ventana=tk.Tk()
ventana.title("Gestor de Datos - Aplicacion GUI")
ventana.geometry("450x400")

# ==============================
# COMPONENTES DE LA INTERFAZ
# ==============================

# Etiqueta que indica al usuario que ingrese un dato
label_titulo=tk.Label(ventana, text="Ingrese un dato en el campo:", font=("Arial", 12))
label_titulo.pack(pady=10)

# Campo de texto donde el usuario escribe la información
entrada_dato=tk.Entry(ventana, width=35)
entrada_dato.pack(pady=5)

# Lista donde se mostrarán los datos agregados
lista_datos=tk.Listbox(ventana, width=45, height=10)
lista_datos.pack(pady=15)

# ==============================
# FUNCIONES (FUNCIONALIDAD)
# ==============================

# Función para agregar datos a la lista
def agregar_dato():
    dato=entrada_dato.get()

    # Verifica que el campo no esté vacío
    if dato != "":
        lista_datos.insert(tk.END, dato)  # agrega el dato a la lista
        entrada_dato.delete(0, tk.END)   # limpia el campo de texto
    else:
        messagebox.showwarning("Advertencia", "Debe ingresar un dato")

# Función para limpiar todos los datos de la lista
def limpiar_datos():
    lista_datos.delete(0, tk.END)

# Función para eliminar el dato seleccionado
def eliminar_dato():
    seleccion = lista_datos.curselection()

    if seleccion:
        lista_datos.delete(seleccion)
    else:
        messagebox.showwarning("Advertencia", "Seleccione un elemento para eliminar")

# ==============================
# BOTONES (EVENTOS)
# ==============================

# Botón para agregar datos
boton_agregar=tk.Button(ventana, text="Agregar", command=agregar_dato)
boton_agregar.pack(pady=5)

# Botón para limpiar toda la lista
boton_limpiar=tk.Button(ventana, text="Limpiar", command=limpiar_datos)
boton_limpiar.pack(pady=5)

# Botón para eliminar un dato seleccionado
boton_eliminar = tk.Button(ventana, text="Eliminar seleccionado", command=eliminar_dato)
boton_eliminar.pack(pady=5)

# ==============================
# EJECUCIÓN DE LA INTERFAZ
# ==============================

ventana.mainloop()
