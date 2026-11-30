# Solución 1: arreglos

## 1. Idea de la solución

Todos los datos se guardan en **arreglos**. Como los valores de experticia y opinión son
enteros entre 0 y 10, los encuestados de cada pregunta se pueden ordenar con
**COUNTING-SORT**, que no compara elementos y toma tiempo lineal. Para ordenar por dos
criterios (opinión y, en un empate, experticia) se usa **RADIX-SORT**: primero se ordena por
el criterio menos importante (experticia) y después por el más importante (opinión), con un
ordenamiento estable.

Las preguntas y los temas se ordenan por **promedios**, que son números reales, así que ahí
no sirve COUNTING-SORT. Para ellos se usa **MERGE-SORT**, cambiando la comparación
`L[i] ≤ R[j]` del MERGE de clase por una función que revisa los tres criterios en orden
(promedio de opinión, promedio de experticia y número de encuestados).

La lista de todos los encuestados se arma recorriendo un arreglo indexado por id desde el id
mayor hasta el menor, y luego se ordena con COUNTING-SORT por experticia. Como COUNTING-SORT
es estable, cuando dos encuestados tienen la misma experticia queda primero el de mayor id,
que es lo que pide el enunciado.

Pasos de la solución:

1. Leer el archivo de entrada (`lector.py`, solo separa el texto).
2. Cargar los datos en los arreglos y calcular los promedios (`cargar_datos`).
3. Ordenar los encuestados de cada pregunta con RADIX-SORT (`ordenar_encuestados`).
4. Ordenar las preguntas de cada tema y luego los temas con MERGE-SORT
   (`ordenar_preguntas_y_temas`).
5. Armar y ordenar la lista de todos los encuestados (`lista_encuestados`).
6. Mostrar el resultado y los datos extra (`mostrar_resultado`, `mostrar_estadisticas`).

## 2. Estructuras de datos

Se usan solo arreglos (en Python, listas usadas como arreglos: se accede por posición y no
se usa ninguna función de ordenamiento del lenguaje).

| Estructura | Contenido |
|---|---|
| Encuestado | Tupla `(id, nombre, experticia, opinion)` |
| `por_id` | Arreglo de tamaño (id máximo + 1); en la posición `i` está el encuestado con id `i`. Permite encontrar un encuestado en O(1) al cargar las preguntas. |
| Pregunta | Arreglo `[codigo, encuestados, prom_opinion, prom_experticia, cantidad]`, donde `encuestados` es un arreglo de encuestados |
| Tema | Arreglo `[nombre, preguntas, prom_opinion, prom_experticia, cantidad]`, donde `preguntas` es un arreglo de preguntas |
| Temas | Arreglo con todos los temas |
| Lista | Arreglo con todos los encuestados, ordenado por experticia |

Pregunta y tema tienen la misma forma a propósito: así el mismo MERGE-SORT sirve para
ordenar los dos.

El promedio de una pregunta se calcula con sus encuestados. El promedio de un tema es el
promedio de los promedios de sus preguntas, y su cantidad es la suma de los encuestados de
sus preguntas, como dice el enunciado.

Arreglos auxiliares de los algoritmos:

- COUNTING-SORT: `C[0..10]` para los conteos y `B[1..n]` para la salida.
- MERGE: `L[1..n1+1]` y `R[1..n2+1]`, con un **centinela** en la última casilla. En clase el
  centinela es ∞; aquí es una pregunta "falsa" con promedios y cantidad en −1, que nunca va
  primero que una pregunta o un tema de verdad.

## 3. Algoritmos

El pseudocódigo sigue la notación de clase: arreglos desde 1, `←` para asignar,
`length[A]` para el tamaño y `campo[x]` para el dato de un elemento (por ejemplo
`opinion[x]`). En el código de Python los arreglos empiezan en 0, por eso allí los índices
están corridos en uno.

### 3.1 Cargar los datos

```
CARGAR-DATOS(E, T)
 1  maxId ← 0
 2  for i ← 1 to length[E]
 3     do if id[E[i]] > maxId
 4           then maxId ← id[E[i]]
 5  porId ← arreglo nuevo [0..maxId]
 6  for i ← 1 to length[E]
 7     do porId[id[E[i]]] ← E[i]
 8  temas ← arreglo nuevo
 9  for i ← 1 to K
10     do preguntas ← arreglo nuevo
11        for j ← 1 to M
12           do encuestados ← arreglo nuevo
13              for cada id en la pregunta j del tema i
14                 do agregar porId[id] a encuestados
15              agregar CREAR-PREGUNTA("i.j", encuestados) a preguntas
16        agregar CREAR-TEMA(nombre del tema i, preguntas) a temas
17  return temas, porId
```

`CREAR-PREGUNTA` recorre los encuestados de la pregunta sumando opiniones y experticias y
divide entre la cantidad. `CREAR-TEMA` hace lo mismo con los promedios de sus preguntas.

### 3.2 Encuestados de cada pregunta: COUNTING-SORT y RADIX-SORT

Es el COUNTING-SORT de clase con dos cambios:

- Las claves van de 0 a 10 (en clase van de 1 a k), por eso `C` empieza en 0.
- Se quiere el orden de mayor a menor, así que se cuenta con la clave `10 − valor`: el
  valor 10 queda con clave 0 y sale primero.

```
COUNTING-SORT-DESC(A, B, clave)
 1  k ← 10
 2  for i ← 0 to k
 3     do C[i] ← 0
 4  for j ← 1 to length[A]
 5     do C[k − clave[A[j]]] ← C[k − clave[A[j]]] + 1
 6  for i ← 1 to k
 7     do C[i] ← C[i] + C[i − 1]
 8  for j ← length[A] downto 1
 9     do B[C[k − clave[A[j]]]] ← A[j]
10        C[k − clave[A[j]]] ← C[k − clave[A[j]]] − 1
```

Igual que en clase, el último ciclo recorre A de atrás hacia adelante, y por eso el
algoritmo es **estable**.

RADIX-SORT de clase ("ordenar del menos al más significativo") con d = 2 dígitos: el
dígito 1 es la experticia y el dígito 2 es la opinión.

```
RADIX-SORT-ENCUESTADOS(A)
 1  COUNTING-SORT-DESC(A, B, experticia)      ▷ dígito 1 (menos significativo)
 2  COUNTING-SORT-DESC(B, A, opinion)         ▷ dígito 2 (más significativo)
 3  return A
```

```
ORDENAR-ENCUESTADOS(temas)
 1  for i ← 1 to length[temas]
 2     do for j ← 1 to length[preguntas[temas[i]]]
 3           do p ← preguntas[temas[i]][j]
 4              encuestados[p] ← RADIX-SORT-ENCUESTADOS(encuestados[p])
```

Ejemplo con la Pregunta 1.2 del enunciado, encuestados 1, 9, 12, 6 con
(experticia, opinión) = (1, 6), (7, 5), (6, 8), (8, 9):

| Paso | Orden |
|---|---|
| Entrada | 1, 9, 12, 6 |
| Por experticia (desc) | 6 (8), 9 (7), 12 (6), 1 (1) |
| Por opinión (desc), estable | 6 (9), 12 (8), 1 (6), 9 (5) |

El resultado (6, 12, 1, 9) es el del enunciado.

### 3.3 Preguntas y temas: MERGE-SORT

Para comparar dos preguntas (o dos temas) se usa:

```
VA-PRIMERO(a, b)
 1  if promOpinion[a] ≠ promOpinion[b]
 2     then return promOpinion[a] > promOpinion[b]
 3  if promExperticia[a] ≠ promExperticia[b]
 4     then return promExperticia[a] > promExperticia[b]
 5  return cantidad[a] ≥ cantidad[b]
```

MERGE-SORT es igual al de clase. En MERGE solo cambia la línea 13 (`L[i] ≤ R[j]` pasa a
ser `VA-PRIMERO(L[i], R[j])`) y el centinela ∞ pasa a ser `CENTINELA`, que tiene promedios
y cantidad en −1 y por eso nunca va primero.

```
MERGE-SORT(A, p, r)
 1  if p < r
 2     then q ← ⌊(p + r)/2⌋
 3          MERGE-SORT(A, p, q)
 4          MERGE-SORT(A, q + 1, r)
 5          MERGE(A, p, q, r)
```

```
MERGE(A, p, q, r)
 1  n1 ← q − p + 1
 2  n2 ← r − q
 3  sean L[1..n1 + 1] y R[1..n2 + 1] arreglos nuevos
 4  for i ← 1 to n1
 5     do L[i] ← A[p + i − 1]
 6  for j ← 1 to n2
 7     do R[j] ← A[q + j]
 8  L[n1 + 1] ← CENTINELA
 9  R[n2 + 1] ← CENTINELA
10  i ← 1
11  j ← 1
12  for k ← p to r
13     do if VA-PRIMERO(L[i], R[j])
14           then A[k] ← L[i]
15                i ← i + 1
16           else A[k] ← R[j]
17                j ← j + 1
```

```
ORDENAR-PREGUNTAS-Y-TEMAS(temas)
 1  for i ← 1 to length[temas]
 2     do MERGE-SORT(preguntas[temas[i]], 1, length[preguntas[temas[i]]])
 3  MERGE-SORT(temas, 1, length[temas])
```

Como VA-PRIMERO devuelve verdadero cuando hay empate total, MERGE toma primero el de la
izquierda y el ordenamiento también queda estable.

### 3.4 Lista de todos los encuestados

```
LISTA-ENCUESTADOS(porId)
 1  lista ← arreglo nuevo
 2  for i ← length[porId] − 1 downto 1
 3     do if porId[i] ≠ NIL
 4           then agregar porId[i] a lista
 5  COUNTING-SORT-DESC(lista, B, experticia)
 6  return B
```

Antes de la línea 5 la lista va de mayor a menor id. Como COUNTING-SORT es estable, los
encuestados con la misma experticia conservan ese orden, o sea, queda primero el de mayor id.

### 3.5 Datos extra

- Preguntas con mayor y menor promedio de opinión y de experticia: un solo recorrido por
  todas las preguntas guardando la mayor y la menor (en un empate se queda la primera).
- Encuestado con mayor y menor experticia: son el primero y el último de la lista ordenada.
- Encuestado con mayor y menor opinión y los promedios generales: un recorrido por la lista.
