# Compresor LZ78

**Aplicación de compresión y descompresión de archivos de texto con interfaz gráfica**

Una aplicación educativa que implementa el algoritmo de compresión sin pérdida **LZ78** (Lempel-Ziv 1978) en Python, permitiendo comprimir y descomprimir archivos de texto con generación de diccionarios dinámicos y análisis de rendimiento.

---

## Características

**Compresión sin pérdida LZ78**
- Algoritmo clásico de compresión basado en diccionarios dinámicos
- Identifica y codifica patrones repetitivos
- Recuperación exacta del contenido original

**Interfaz Gráfica Intuitiva**
- Desarrollada con Tkinter
- Carga de archivos con explorador visual
- Visualización de estadísticas en tiempo real
- Manejo automático de errores

**Métricas de Rendimiento**
- Tamaño original vs tamaño comprimido
- Porcentaje de compresión alcanzado
- Visualización del diccionario generado
- Archivo auxiliar con diccionario completo

**Validaciones Integradas**
- Detección de archivos vacíos
- Verificación de formato UTF-8
- Control de existencia de archivos
- Manejo de excepciones

---

## Requisitos

- **Python 3.7+**
- **Tkinter** (incluido por defecto en Python)
- Opcional: Git para control de versiones


### Comprimir un archivo

1. **Haz clic en "Seleccionar archivo"** en la sección "Archivo a comprimir"
2. **Elige un archivo `.txt`** de tu sistema
3. **Haz clic en "Comprimir"**
4. **Selecciona dónde guardar** el archivo comprimido (formato `.lz78`)
5. **Visualiza las estadísticas** de compresión en el mensaje de confirmación

**Ejemplo de salida:**
```
✔ COMPRESIÓN EXITOSA

Archivo original: /ruta/archivo.txt
Archivo comprimido: /ruta/archivo.lz78

ESTADÍSTICAS:
 - Tamaño original: 1024 bytes
 - Tamaño comprimido: 512 bytes
 - Porcentaje de compresión: 50.0%

Diccionario generado (primeros 20 elementos):
{1: 'a', 2: 'ab', 3: 'abc', ...}
```

### Descomprimir un archivo

1. **Haz clic en "Seleccionar archivo"** en la sección "Archivo .lz78 a descomprimir"
2. **Elige un archivo `.lz78`** previamente comprimido
3. **Haz clic en "Descomprimir"**
4. **Selecciona dónde guardar** el archivo original recuperado
5. **El texto original se reconstruye exactamente**

---

## Estructura del Proyecto

```
compresor-lz78/
│
├── README.md                          # Este archivo
├── interfaz_cargar_archivo.py         # Interfaz gráfica (GUI principal)
├── io_utils.py                        # Funciones de I/O y validación
├── LZ78.py                            # Implementación del algoritmo LZ78
│
├── Informe_CompresiónLz78.pdf        # Documentación técnica completa
│
└── examples/
    └── ejemplo.txt                    # Archivo de ejemplo para pruebas
```

### Descripción de módulos

| Archivo | Descripción |
|---------|-------------|
| `interfaz_cargar_archivo.py` | Aplicación principal con GUI en Tkinter. Define la ventana, botones y campos de texto. |
| `io_utils.py` | Funciones para seleccionar archivos, validar entrada y manejar la compresión/descompresión. |
| `LZ78.py` | Implementación del algoritmo LZ78 con funciones de compresión y descompresión. |

---

## Cómo funciona el algoritmo LZ78

### Compresión
1. Lee el archivo de entrada carácter por carácter
2. Construye dinámicamente un diccionario de cadenas
3. Genera pares `(prefijo, carácter)` que representan patrones
4. Almacena el resultado en formato binario comprimido

### Descompresión
1. Lee los pares `(prefijo, carácter)` del archivo comprimido
2. Reconstruye el diccionario dinámico
3. Recupera exactamente el contenido original
4. Guarda el archivo descomprimido

**Ejemplo visual:**
```
Entrada: "abcabc"
Diccionario generado:
  1: 'a'
  2: 'ab'
  3: 'abc'
  4: 'abca'
  5: 'abcab'
  6: 'abcabc'

Salida comprimida: [(0,'a'), (1,'b'), (2,'c'), (3,'a'), (5,'b'), (6,'c')]
```

---

## Archivos Generados

Cuando comprimes un archivo, se generan:

1. **`archivo.lz78`** - Archivo comprimido en formato binario
2. **`archivo_diccionario.txt`** - Archivo de texto con el diccionario completo (para análisis)

**Ejemplo de contenido del diccionario:**
```
=== DICCIONARIO LZ78 ===

Índice: 1
Contenido: 'a'
Salida asociada: (0, 'a')
--------------------------

Índice: 2
Contenido: 'ab'
Salida asociada: (1, 'b')
--------------------------
```

---

## Validaciones Implementadas

La aplicación verifica automáticamente:

- Existencia del archivo
- Archivo no vacío
- Formato UTF-8 válido
- Extensión correcta (`.txt` para comprimir, `.lz78` para descomprimir)
- Permisos de lectura/escritura

---

## Contexto Académico

Este proyecto fue desarrollado como **examen final** de la materia **"Teoría de la Información"** en la Universidad Distrital Francisco José de Caldas.

**Autores:** Cristian David Cangrejo Arias, Juan Esteban Ovalle Cañón

Para información técnica detallada, consulta: `Informe_CompresiónLz78.pdf`

---

## Ejemplo de uso en terminal

```bash
# Ejecutar la aplicación
$ python interfaz_cargar_archivo.py

# Se abrirá una ventana gráfica con dos secciones:
# - Sección superior: Comprimir archivo
# - Sección inferior: Descomprimir archivo
```

---

## Resolución de problemas

### "ModuleNotFoundError: No module named 'tkinter'"

En Linux, instala tkinter:
```bash
sudo apt-get install python3-tk
```

En macOS:
```bash
brew install python-tk@3.9
```

### El archivo comprimido es muy grande

Esto es normal para archivos con poco contenido repetitivo. LZ78 es eficiente principalmente con texto que contiene patrones reiterativos.

### "El archivo está vacío"

Asegúrate de que el archivo `.txt` contenga al menos un carácter.

---

## Referencias

- [1] D. Salomon, *Data Compression: The Complete Reference*. Springer, 2007.
- [2] K. Sayood, *Introduction to Data Compression*. Morgan Kaufmann, 2017.
- [3] A. Lempel and J. Ziv, "Compression of individual sequences via variable-rate coding," IEEE Transactions on Information Theory, vol. 24, no. 5, pp. 530–536, 1978.
- [4] T. Welch, "A technique for high-performance data compression," Computer, vol. 17, no. 06, pp. 8–19, 1984.
- [5] T. M. Cover and J. A. Thomas, *Elements of Information Theory*. Wiley, 2006.
