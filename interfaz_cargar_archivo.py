import tkinter as tk
from tkinter import *
from tkinter import messagebox
from io_utils import (
    seleccionar_archivo_entrada,
    seleccionar_archivo_comprimido,
    comprimir,
    descomprimir
)


def ajustes_vent():
    Label(
        ventana,
        text="Archivo a comprimir:",
        bg="steelblue",
        font=('', 10, 'bold')
    ).grid(row=0, column=0, padx=5, pady=5)

    ventana.entrada_comp = Text(ventana, height=3, width=45, font=('Arial', 10))
    ventana.entrada_comp.grid(row=0, column=1, padx=5, pady=5)

    Button(
        ventana, text="Seleccionar archivo",
        width=20, height=2,
        command=accion_seleccionar_archivo_comprimir
    ).grid(row=0, column=2, padx=5, pady=5)

    Button(
        ventana, text="Comprimir", width=20, height=2,
        command=accion_comprimir
    ).grid(row=0, column=3, padx=5, pady=5)


    Label(
        ventana,
        text="Archivo .lz78 a descomprimir:",
        bg="steelblue",
        font=('', 10, 'bold')
    ).grid(row=1, column=0, padx=5, pady=5)

    ventana.entrada_desc = Text(ventana, height=3, width=45, font=('Arial', 10))
    ventana.entrada_desc.grid(row=1, column=1, padx=5, pady=5)

    Button(
        ventana, text="Seleccionar archivo",
        width=20, height=2,
        command=accion_seleccionar_archivo_descomprimir
    ).grid(row=1, column=2, padx=5, pady=5)

    Button(
        ventana, text="Descomprimir", width=20, height=2,
        command=accion_descomprimir
    ).grid(row=1, column=3, padx=5, pady=5)


def accion_seleccionar_archivo_comprimir():
    ruta = seleccionar_archivo_entrada()
    if ruta:
        ventana.entrada_comp.delete("1.0", END)
        ventana.entrada_comp.insert("1.0", ruta)
        ventana.ruta_comp = ruta


def accion_comprimir():
    if not hasattr(ventana, "ruta_comp"):
        messagebox.showerror("Error", "Primero selecciona un archivo.")
        return

    resultado = comprimir(ventana.ruta_comp)

    if resultado is None:
        return

    datos, ruta_salida = resultado

    mensaje = (
        "✔ COMPRESIÓN EXITOSA\n\n"
        f"Archivo original: {ventana.ruta_comp}\n"
        f"Archivo comprimido: {ruta_salida}\n\n"
        f"ESTADÍSTICAS:\n"
        f" - Tamaño original: {datos['tam_original']} bytes\n"
        f" - Tamaño comprimido: {datos['tam_comprimido']} bytes\n"
        f" - Porcentaje de compresión: {datos['porcentaje_compresion']}%\n\n"
        "Diccionario generado (primeros 20 elementos):\n"
        f"{dict(list(datos['diccionario'].items())[:20])}"
    )

    messagebox.showinfo("Estadísticas de Compresión", mensaje)



def accion_seleccionar_archivo_descomprimir():
    ruta = seleccionar_archivo_comprimido()
    if ruta:
        ventana.entrada_desc.delete("1.0", END)
        ventana.entrada_desc.insert("1.0", ruta)
        ventana.ruta_desc = ruta


def accion_descomprimir():
    if not hasattr(ventana, "ruta_desc"):
        messagebox.showerror("Error", "Primero selecciona un archivo .lz78.")
        return

    resultado = descomprimir(ventana.ruta_desc)

    if resultado is None:
        return

    datos, ruta_salida = resultado

    mensaje = (
        "DESCOMPRESIÓN EXITOSA\n\n"
        f"Archivo generado: {ruta_salida}\n\n"
        f"Diccionario reconstruido (primeros 20):\n"
        f"{dict(list(datos['diccionario'].items())[:20])}"
    )

    messagebox.showinfo("Resultado de Descompresión", mensaje)

ventana = tk.Tk()
ventana.title("Compresor LZ78 - Examen Final")
ventana.config(background="steelblue")
ajustes_vent()
ventana.mainloop()
