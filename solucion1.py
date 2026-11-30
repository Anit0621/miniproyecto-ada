# Solucion 1: arreglos
#
# Los datos se guardan en arreglos (listas de Python usadas como arreglos):
#   - un encuestado es una tupla (id, nombre, experticia, opinion)
#   - una pregunta es un arreglo [codigo, encuestados, prom_opinion, prom_experticia, cantidad]
#   - un tema es un arreglo [nombre, preguntas, prom_opinion, prom_experticia, cantidad]
#
# Uso: python solucion1.py [archivo_entrada]

import sys
from lector import leer_archivo

# Posiciones de los datos de un encuestado
ID = 0
NOMBRE = 1
EXPERTICIA = 2
OPINION = 3

# Posiciones de los datos de una pregunta o de un tema
CODIGO = 0           # en un tema es su nombre
ELEMENTOS = 1        # encuestados de la pregunta o preguntas del tema
PROM_OPINION = 2
PROM_EXPERTICIA = 3
CANTIDAD = 4         # numero de encuestados


def crear_pregunta(codigo, encuestados):
    suma_opinion = 0
    suma_experticia = 0
    for e in encuestados:
        suma_opinion = suma_opinion + e[OPINION]
        suma_experticia = suma_experticia + e[EXPERTICIA]
    n = len(encuestados)
    return [codigo, encuestados, suma_opinion / n, suma_experticia / n, n]


def crear_tema(nombre, preguntas):
    # El promedio del tema es el promedio de los promedios de sus preguntas
    suma_opinion = 0
    suma_experticia = 0
    cantidad = 0
    for p in preguntas:
        suma_opinion = suma_opinion + p[PROM_OPINION]
        suma_experticia = suma_experticia + p[PROM_EXPERTICIA]
        cantidad = cantidad + p[CANTIDAD]
    m = len(preguntas)
    return [nombre, preguntas, suma_opinion / m, suma_experticia / m, cantidad]


def cargar_datos(encuestados, temas):
    # Arreglo indexado por id para encontrar a cada encuestado en O(1)
    max_id = 0
    for e in encuestados:
        if e[ID] > max_id:
            max_id = e[ID]
    por_id = [None] * (max_id + 1)
    for e in encuestados:
        por_id[e[ID]] = e

    # Arreglo de temas, cada uno con su arreglo de preguntas
    arreglo_temas = []
    for i in range(len(temas)):
        nombre_tema = temas[i][0]
        ids_preguntas = temas[i][1]
        arreglo_preguntas = []
        for j in range(len(ids_preguntas)):
            codigo = str(i + 1) + "." + str(j + 1)
            arreglo_encuestados = []
            for id_encuestado in ids_preguntas[j]:
                arreglo_encuestados.append(por_id[id_encuestado])
            arreglo_preguntas.append(crear_pregunta(codigo, arreglo_encuestados))
        arreglo_temas.append(crear_tema(nombre_tema, arreglo_preguntas))

    return arreglo_temas, por_id


# ---------------------------------------------------------------
# Ordenamiento de los encuestados de cada pregunta
# ---------------------------------------------------------------

def counting_sort(A, campo):
    # COUNTING-SORT de clase. Las claves (experticia u opinion) van de 0 a 10.
    # Como se quiere de mayor a menor se usa la clave 10 - valor.
    # Es estable: los que tienen la misma clave quedan en el orden que traian.
    k = 10
    C = [0] * (k + 1)
    B = [None] * len(A)

    for j in range(len(A)):
        clave = k - A[j][campo]
        C[clave] = C[clave] + 1
    # C[i] queda con el numero de elementos con clave <= i
    for i in range(1, k + 1):
        C[i] = C[i] + C[i - 1]
    # Se recorre de atras hacia adelante para que sea estable
    for j in range(len(A) - 1, -1, -1):
        clave = k - A[j][campo]
        B[C[clave] - 1] = A[j]
        C[clave] = C[clave] - 1

    return B


def radix_sort(A):
    # RADIX-SORT de clase con d = 2 "digitos": primero el menos importante
    # (experticia) y luego el mas importante (opinion), con un ordenamiento estable.
    A = counting_sort(A, EXPERTICIA)
    A = counting_sort(A, OPINION)
    return A


def ordenar_encuestados(temas):
    for tema in temas:
        for pregunta in tema[ELEMENTOS]:
            pregunta[ELEMENTOS] = radix_sort(pregunta[ELEMENTOS])


# ---------------------------------------------------------------
# Ordenamiento de preguntas y temas (Merge sort)
# ---------------------------------------------------------------

# Centinela del MERGE: hace el papel del infinito de clase. Tiene promedios y
# cantidad negativos, asi que nunca le gana a una pregunta o tema de verdad.
CENTINELA = [None, None, -1, -1, -1]


def va_primero(a, b):
    # True si a debe ir antes que b (o empatan en todo).
    # Primero el mayor promedio de opinion, luego el mayor promedio de
    # experticia y luego el que tenga mas encuestados.
    if a[PROM_OPINION] != b[PROM_OPINION]:
        return a[PROM_OPINION] > b[PROM_OPINION]
    if a[PROM_EXPERTICIA] != b[PROM_EXPERTICIA]:
        return a[PROM_EXPERTICIA] > b[PROM_EXPERTICIA]
    return a[CANTIDAD] >= b[CANTIDAD]


def merge(A, p, q, r):
    # MERGE de clase: mezcla A[p..q] y A[q+1..r], que ya estan ordenados
    n1 = q - p + 1
    n2 = r - q
    L = []
    R = []
    for i in range(n1):
        L.append(A[p + i])
    for j in range(n2):
        R.append(A[q + 1 + j])
    L.append(CENTINELA)
    R.append(CENTINELA)

    i = 0
    j = 0
    for k in range(p, r + 1):
        if va_primero(L[i], R[j]):
            A[k] = L[i]
            i = i + 1
        else:
            A[k] = R[j]
            j = j + 1


def merge_sort(A, p, r):
    # MERGE-SORT de clase
    if p < r:
        q = (p + r) // 2
        merge_sort(A, p, q)
        merge_sort(A, q + 1, r)
        merge(A, p, q, r)


def ordenar_preguntas_y_temas(temas):
    for tema in temas:
        preguntas = tema[ELEMENTOS]
        merge_sort(preguntas, 0, len(preguntas) - 1)
    merge_sort(temas, 0, len(temas) - 1)


# ---------------------------------------------------------------
# Lista de todos los encuestados
# ---------------------------------------------------------------

def lista_encuestados(por_id):
    # Primero se arma el arreglo de id mayor a id menor recorriendo por_id
    # de atras hacia adelante. Luego COUNTING-SORT por experticia: como es
    # estable, en un empate de experticia queda primero el de mayor id.
    lista = []
    for i in range(len(por_id) - 1, 0, -1):
        if por_id[i] is not None:
            lista.append(por_id[i])
    return counting_sort(lista, EXPERTICIA)


# ---------------------------------------------------------------
# Solucion completa y salida
# ---------------------------------------------------------------

def resolver(encuestados, temas):
    # Carga los datos en los arreglos y hace todos los ordenamientos
    arreglo_temas, por_id = cargar_datos(encuestados, temas)
    ordenar_encuestados(arreglo_temas)
    ordenar_preguntas_y_temas(arreglo_temas)
    lista = lista_encuestados(por_id)
    return arreglo_temas, lista


def promedio_texto(valor):
    # El promedio entre corchetes y con 2 decimales, por ejemplo [8.25]
    return "[" + format(valor, ".2f") + "]"


def mostrar_resultado(temas, lista):
    for tema in temas:
        print(promedio_texto(tema[PROM_OPINION]) + " " + tema[CODIGO] + ":")
        for pregunta in tema[ELEMENTOS]:
            ids = ""
            for i in range(len(pregunta[ELEMENTOS])):
                if i > 0:
                    ids = ids + ", "
                ids = ids + str(pregunta[ELEMENTOS][i][ID])
            print("    " + promedio_texto(pregunta[PROM_OPINION]) + " Pregunta " +
                  pregunta[CODIGO] + ": (" + ids + ")")

    print("Lista de encuestados:")
    ids = ""
    for i in range(len(lista)):
        if i > 0:
            ids = ids + ", "
        ids = ids + str(lista[i][ID])
    print("{" + ids + "}")


# ---------------------------------------------------------------
# Datos extra que pide el enunciado
# ---------------------------------------------------------------

def encuestado_texto(e):
    return ("(" + str(e[ID]) + ", Nombre:'" + e[NOMBRE] + "', Experticia:" +
            str(e[EXPERTICIA]) + ", Opinion:" + str(e[OPINION]) + ")")


def pregunta_texto(pregunta, campo):
    return promedio_texto(pregunta[campo]) + " Pregunta: " + pregunta[CODIGO]


def mostrar_estadisticas(temas, lista):
    # Preguntas con mayor y menor promedio: un solo recorrido por todas las
    # preguntas. En un empate se queda la primera que aparece.
    primera = temas[0][ELEMENTOS][0]
    mayor_opinion = primera
    menor_opinion = primera
    mayor_experticia = primera
    menor_experticia = primera
    for tema in temas:
        for pregunta in tema[ELEMENTOS]:
            if pregunta[PROM_OPINION] > mayor_opinion[PROM_OPINION]:
                mayor_opinion = pregunta
            if pregunta[PROM_OPINION] < menor_opinion[PROM_OPINION]:
                menor_opinion = pregunta
            if pregunta[PROM_EXPERTICIA] > mayor_experticia[PROM_EXPERTICIA]:
                mayor_experticia = pregunta
            if pregunta[PROM_EXPERTICIA] < menor_experticia[PROM_EXPERTICIA]:
                menor_experticia = pregunta

    # La lista ya esta ordenada por experticia: el primero tiene la mayor
    # y el ultimo la menor. Para la opinion se hace un recorrido.
    n = len(lista)
    mas_experto = lista[0]
    menos_experto = lista[n - 1]
    mayor_op = lista[0]
    menor_op = lista[0]
    suma_experticia = 0
    suma_opinion = 0
    for e in lista:
        if e[OPINION] > mayor_op[OPINION]:
            mayor_op = e
        if e[OPINION] < menor_op[OPINION]:
            menor_op = e
        suma_experticia = suma_experticia + e[EXPERTICIA]
        suma_opinion = suma_opinion + e[OPINION]

    print()
    print("Resultados:")
    print("Pregunta con mayor promedio de opinion: " + pregunta_texto(mayor_opinion, PROM_OPINION))
    print("Pregunta con menor promedio de opinion: " + pregunta_texto(menor_opinion, PROM_OPINION))
    print("Pregunta con mayor promedio de experticia: " +
          pregunta_texto(mayor_experticia, PROM_EXPERTICIA))
    print("Pregunta con menor promedio de experticia: " +
          pregunta_texto(menor_experticia, PROM_EXPERTICIA))
    print("Encuestado con mayor experticia: " + encuestado_texto(mas_experto))
    print("Encuestado con menor experticia: " + encuestado_texto(menos_experto))
    print("Encuestado con mayor opinion: " + encuestado_texto(mayor_op))
    print("Encuestado con menor opinion: " + encuestado_texto(menor_op))
    print("Promedio de experticia de los encuestados: " + format(suma_experticia / n, ".2f"))
    print("Promedio de opinion de los encuestados: " + format(suma_opinion / n, ".2f"))


if __name__ == "__main__":
    ruta = "entradas/ejemplo_enunciado.txt"
    if len(sys.argv) > 1:
        ruta = sys.argv[1]

    k, m, n_min, n_max, encuestados, temas = leer_archivo(ruta)
    arreglo_temas, lista = resolver(encuestados, temas)
    mostrar_resultado(arreglo_temas, lista)
    mostrar_estadisticas(arreglo_temas, lista)
