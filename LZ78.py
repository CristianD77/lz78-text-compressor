import os
import struct

def comprimir_archivo(ruta_archivo, ruta_salida):
    if not os.path.exists(ruta_archivo):
        raise FileNotFoundError("El archivo no existe.")

    with open(ruta_archivo, "r", encoding="utf-8") as f:
        data = f.read()

    if data.strip() == "":
        raise ValueError("El archivo está vacío.")

    dicc_str_to_index = {}     # cadena → índice
    salida = []                # lista de (prefijo, caracter)
    buffer = ""

    index = 1
    i = 0

    while i < len(data):
        buffer = data[i]

        while buffer in dicc_str_to_index and i + 1 < len(data):
            i += 1
            buffer += data[i]

        if buffer in dicc_str_to_index:
            prefijo = dicc_str_to_index[buffer]
            caracter = ""
        else:
            prefijo = dicc_str_to_index.get(buffer[:-1], 0)
            caracter = buffer[-1]
            dicc_str_to_index[buffer] = index
            index += 1

        salida.append((prefijo, caracter))
        i += 1

    # Guardar
    with open(ruta_salida, "wb") as f:
        for prefijo, caracter in salida:
            # prefijo como entero de 4 bytes
            f.write(struct.pack("I", prefijo))
            # caracter: si existe, guardamos 1 byte, si no, 0
            if caracter:
                f.write(struct.pack("B", ord(caracter)))
            else:
                f.write(struct.pack("B", 0))


    ruta_diccionario = ruta_salida.replace(".lz78", "_diccionario.txt")

    with open(ruta_diccionario, "w", encoding="utf-8") as f:
        f.write("=== DICCIONARIO LZ78 ===\n\n")

        for cadena, idx in dicc_str_to_index.items():
            if len(cadena) == 1:
                pref = 0
                car = cadena
            else:
                pref = dicc_str_to_index[cadena[:-1]]
                car = cadena[-1]

            f.write(
                f"Índice: {idx}\n"
                f"Contenido: '{cadena}'\n"
                f"Salida asociada: ({pref}, '{car}')\n"
                "--------------------------\n"
            )

    tam_original = os.path.getsize(ruta_archivo)
    tam_comprimido = os.path.getsize(ruta_salida)
    porcentaje = round((1 - (tam_comprimido / tam_original)) * 100, 2)

    return {
        "diccionario": dicc_str_to_index,
        "salida": salida,
        "tam_original": tam_original,
        "tam_comprimido": tam_comprimido,
        "porcentaje_compresion": porcentaje,
        "ruta_diccionario": ruta_diccionario
    }


def descomprimir_archivo(ruta_comprimido, ruta_salida):
    if not os.path.exists(ruta_comprimido):
        raise FileNotFoundError("El archivo comprimido no existe.")

    salida = []
    with open(ruta_comprimido, "rb") as f:
        while True:
            chunk = f.read(5)  # 4 bytes prefijo + 1 byte caracter
            if not chunk:
                break
            prefijo = struct.unpack("I", chunk[:4])[0]
            caracter_code = struct.unpack("B", chunk[4:])[0]
            caracter = chr(caracter_code) if caracter_code != 0 else ""
            salida.append((prefijo, caracter))

    diccionario = {}
    texto = ""
    index = 1

    for prefijo, caracter in salida:
        if prefijo == 0:
            cadena = caracter
        else:
            cadena = diccionario[prefijo] + caracter

        texto += cadena
        diccionario[index] = cadena
        index += 1

    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(texto)

    return {
        "diccionario": diccionario,
        "texto": texto,
        "tam_descomprimido": len(texto)
    }