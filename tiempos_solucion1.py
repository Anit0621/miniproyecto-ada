# Mide el tiempo de la Solucion 1 con los archivos de prueba
#
# Uso: python tiempos_solucion1.py
#
# Se mide solo la solucion (cargar en los arreglos y ordenar), no la lectura
# del archivo ni la impresion. Cada archivo se corre varias veces y se saca
# el promedio. El resultado tambien se guarda en resultados/tiempos_solucion1.txt

import os
import time
from lector import leer_archivo
from solucion1 import resolver

ARCHIVOS = ["entradas/ejemplo_enunciado.txt",
            "entradas/prueba1.txt",
            "entradas/prueba2.txt",
            "entradas/prueba3.txt",
            "entradas/prueba4.txt"]

REPETICIONES = 5


def medir(ruta):
    k, m, n_min, n_max, encuestados, temas = leer_archivo(ruta)
    total = 0
    for i in range(REPETICIONES):
        inicio = time.perf_counter()
        resolver(encuestados, temas)
        fin = time.perf_counter()
        total = total + (fin - inicio)
    promedio_ms = total / REPETICIONES * 1000
    return k, m, len(encuestados), promedio_ms


if __name__ == "__main__":
    lineas = []
    lineas.append("archivo K M N tiempo_ms")
    print("Archivo                         K     M        N    Tiempo (ms)")
    for ruta in ARCHIVOS:
        k, m, n, tiempo = medir(ruta)
        nombre = os.path.basename(ruta)
        print(nombre.ljust(28) + str(k).rjust(5) + str(m).rjust(6) +
              str(n).rjust(9) + format(tiempo, ".3f").rjust(15))
        lineas.append(nombre + " " + str(k) + " " + str(m) + " " + str(n) +
                      " " + format(tiempo, ".3f"))

    if not os.path.exists("resultados"):
        os.mkdir("resultados")
    archivo = open("resultados/tiempos_solucion1.txt", "w", encoding="utf-8")
    for linea in lineas:
        archivo.write(linea + "\n")
    archivo.close()
    print("Guardado en resultados/tiempos_solucion1.txt")
