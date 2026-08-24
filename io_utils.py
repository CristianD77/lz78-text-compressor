import os
from tkinter import filedialog, messagebox
from LZ78 import comprimir_archivo, descomprimir_archivo


def seleccionar_archivo_entrada():
    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo a comprimir",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )

    if not ruta:
        messagebox.showerror("Error", "No seleccionaste ningún archivo.")
        return None

    if not os.path.exists(ruta):
        messagebox.showerror("Error", "El archivo no existe.")
        return None

    if os.path.getsize(ruta) == 0:
        messagebox.showerror("Error", "El archivo está vacío.")
        return None

    return ruta


def seleccionar_archivo_comprimido():
    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo comprimido LZ78",
        filetypes=[("Archivo LZ78", "*.lz78"), ("Todos los archivos", "*.*")]
    )

    if not ruta:
        messagebox.showerror("Error", "No seleccionaste ningún archivo .lz78.")
        return None

    if not os.path.exists(ruta):
        messagebox.showerror("Error", "El archivo no existe.")
        return None

    return ruta


def seleccionar_destino(tipo="txt"):
    if tipo == "lz78":
        ext = ".lz78"
        descripcion = "Archivo comprimido LZ78"
    else:
        ext = ".txt"
        descripcion = "Archivo de texto"

    ruta = filedialog.asksaveasfilename(
        title="Guardar archivo como",
        defaultextension=ext,
        filetypes=[(descripcion, f"*{ext}")]
    )

    if not ruta:
        messagebox.showerror("Error", "No seleccionaste un destino de guardado.")
        return None

    return ruta


def comprimir(ruta_entrada):
    if not ruta_entrada:
        return None

    ruta_salida = seleccionar_destino("lz78")
    if not ruta_salida:
        return None

    try:
        resultado = comprimir_archivo(ruta_entrada, ruta_salida)
        messagebox.showinfo(
            "Compresión exitosa",
            f"Archivo comprimido guardado en:\n{ruta_salida}"
        )
        return resultado, ruta_salida
    except Exception as e:
        messagebox.showerror("Error al comprimir", str(e))
        return None


def descomprimir(ruta_comprimido):
    if not ruta_comprimido:
        return None

    ruta_salida = seleccionar_destino("txt")
    if not ruta_salida:
        return None

    try:
        resultado = descomprimir_archivo(ruta_comprimido, ruta_salida)
        messagebox.showinfo(
            "Descompresión exitosa",
            f"Archivo descomprimido guardado en:\n{ruta_salida}"
        )
        return resultado, ruta_salida
    except Exception as e:
        messagebox.showerror("Error al descomprimir", str(e))
        return None

