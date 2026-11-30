# Lector de los archivos de entrada (ver entradas/formato.txt)
#
# Este modulo solo lee el texto del archivo y separa los datos.
# Cada solucion se encarga de cargarlos en su propia estructura
# de datos, ordenarlos y mostrarlos.


def leer_archivo(ruta):
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = []
    for linea in archivo:
        linea = linea.strip()
        if linea != "":
            lineas.append(linea)
    archivo.close()

    # Linea 1: K M Nmin Nmax
    partes = lineas[0].split()
    k = int(partes[0])
    m = int(partes[1])
    n_min = int(partes[2])
    n_max = int(partes[3])

    # Linea 2: numero de encuestados
    n = int(lineas[1])

    # Encuestados: id,nombre,experticia,opinion
    encuestados = []
    pos = 2
    for i in range(n):
        datos = lineas[pos].split(",")
        id_encuestado = int(datos[0])
        nombre = datos[1]
        experticia = int(datos[2])
        opinion = int(datos[3])
        encuestados.append((id_encuestado, nombre, experticia, opinion))
        pos = pos + 1

    # Temas: nombre del tema y luego M lineas con los id de cada pregunta
    temas = []
    for i in range(k):
        nombre_tema = lineas[pos]
        pos = pos + 1
        preguntas = []
        for j in range(m):
            ids = []
            for valor in lineas[pos].split():
                ids.append(int(valor))
            preguntas.append(ids)
            pos = pos + 1
        temas.append((nombre_tema, preguntas))

    return k, m, n_min, n_max, encuestados, temas


# Prueba rapida: python lector.py entradas/ejemplo_enunciado.txt
if __name__ == "__main__":
    import sys

    ruta = "entradas/ejemplo_enunciado.txt"
    if len(sys.argv) > 1:
        ruta = sys.argv[1]

    k, m, n_min, n_max, encuestados, temas = leer_archivo(ruta)
    print("K =", k, " M =", m, " Nmin =", n_min, " Nmax =", n_max)
    print("Encuestados:", len(encuestados))
    for e in encuestados:
        print("  ", e)
    for tema in temas:
        print(tema[0])
        for j in range(len(tema[1])):
            print("   Pregunta", j + 1, ":", tema[1][j])
