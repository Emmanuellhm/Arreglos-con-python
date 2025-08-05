# Tipos de datos en Python

"""
Identificadores o tipos de datos primitivos:
- Números (reales o enteros)
- Booleanos (True / False)
- Cadenas de texto (str)

Tipos de datos no primitivos:
- Listas
- Tuplas
- Diccionarios
- Sets (conjuntos)
- Rangos
- Arreglos: vectores, matrices
"""

# ---- Entrada de palabra hasta que NO sea "S" (o "s") ----
palabra = input("Ingrese una palabra: ")

while palabra.lower() == "s":
    palabra = input("Ingrese una palabra distinta de 'S': ")

print("Fin del ciclo while")

# ---- Control con while infinito (True) + break ----

contador = 0

while True:
    if contador == 10:
        print("El contador ha llegado a 10")
        break  # rompe el ciclo
    print("Contador:", contador)
    contador += 1
else:
    # Este else solo se ejecutaría si el while termina de forma natural (sin break)
    print("El contador no ha llegado a 10")

print("El ciclo while ha terminado correctamente")