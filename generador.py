# Generador de instancias de prueba con el formato de entradas/formato.txt
#
# Uso:
#   python generador.py K M Nmin Nmax archivo_salida [semilla]
#
# Ejemplo:
#   python generador.py 10 10 5 20 entradas/prueba2.txt 2
#
# Cada pregunta recibe una cantidad aleatoria de encuestados entre Nmin y Nmax,
# y cada encuestado responde una sola pregunta (no se repiten).

import random
import sys

NOMBRES = ["Sofia", "Alejandro", "Valentina", "Juan", "Martina", "Sebastian",
           "Camila", "Mateo", "Isabella", "Daniel", "Luciana", "Lucas",
           "Mariana", "Santiago", "Gabriela", "Andres", "Laura", "Felipe",
           "Paula", "Nicolas", "Sara", "David", "Manuela", "Samuel"]

APELLIDOS = ["Garcia", "Torres", "Rodriguez", "Lopez", "Martinez", "Perez",
             "Fernandez", "Gonzalez", "Diaz", "Ruiz", "Sanchez", "Vasquez",
             "Gomez", "Ramirez", "Castro", "Moreno", "Rojas", "Herrera",
             "Mejia", "Ortiz", "Cardenas", "Rios", "Vargas", "Salazar"]


def generar(k, m, n_min, n_max, ruta, semilla):
    random.seed(semilla)

    # Cuantos encuestados tiene cada pregunta
    cantidades = []
    total = 0
    for i in range(k * m):
        cantidad = random.randint(n_min, n_max)
        cantidades.append(cantidad)
        total = total + cantidad

    archivo = open(ruta, "w", encoding="utf-8")
    archivo.write(str(k) + " " + str(m) + " " + str(n_min) + " " + str(n_max) + "\n")
    archivo.write(str(total) + "\n")

    # Encuestados con id de 1 a total
    for id_encuestado in range(1, total + 1):
        nombre = random.choice(NOMBRES) + " " + random.choice(APELLIDOS)
        experticia = random.randint(0, 10)
        opinion = random.randint(0, 10)
        archivo.write(str(id_encuestado) + "," + nombre + "," +
                      str(experticia) + "," + str(opinion) + "\n")

    # Se reparten los id en orden aleatorio para que cada uno quede en una sola pregunta
    ids = []
    for id_encuestado in range(1, total + 1):
        ids.append(id_encuestado)
    random.shuffle(ids)

    pos = 0
    pregunta = 0
    for i in range(k):
        archivo.write("Tema " + str(i + 1) + "\n")
        for j in range(m):
            linea = ""
            for c in range(cantidades[pregunta]):
                if c > 0:
                    linea = linea + " "
                linea = linea + str(ids[pos])
                pos = pos + 1
            archivo.write(linea + "\n")
            pregunta = pregunta + 1

    archivo.close()
    return total


if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Uso: python generador.py K M Nmin Nmax archivo_salida [semilla]")
        sys.exit(1)

    k = int(sys.argv[1])
    m = int(sys.argv[2])
    n_min = int(sys.argv[3])
    n_max = int(sys.argv[4])
    ruta = sys.argv[5]
    semilla = 1
    if len(sys.argv) > 6:
        semilla = int(sys.argv[6])

    if k <= 0 or m <= 0 or n_min <= 0 or n_max <= 0:
        print("K, M, Nmin y Nmax deben ser enteros positivos")
        sys.exit(1)
    if n_min >= n_max:
        print("Nmin debe ser menor que Nmax")
        sys.exit(1)

    total = generar(k, m, n_min, n_max, ruta, semilla)
    print("Archivo", ruta, "generado con", total, "encuestados")
