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

## 4. Complejidad teórica

Notación: **N** = número total de encuestados, **K** = temas, **M** = preguntas por tema,
**P = K·M** = número de preguntas y **n_i** = encuestados de la pregunta i, con
Σ n_i = N. Como cada pregunta tiene al menos Nmin ≥ 1 encuestados, **P ≤ N**.

### 4.1 COUNTING-SORT-DESC

Análisis por bloques, como en clase (k = 10 es constante):

| Bloque | Veces |
|---|---|
| Líneas 2–3 (inicializar C) | k + 1 |
| Líneas 4–5 (contar) | n |
| Líneas 6–7 (acumular) | k |
| Líneas 8–10 (pasar a B) | n |

T(n) = O(2n + 2k + 1). Como k = 10 es constante, **T(n) = O(n)**. No hay mejor ni peor
caso: los cuatro ciclos se repiten siempre el mismo número de veces, sin importar cómo
vengan los datos, así que T(n) = Θ(n).

Tabla de los pasos de clase (operación básica: línea 9, poner un elemento en B):

| | |
|---|---|
| Tamaño de entrada | n, el número de elementos del arreglo A |
| Operación básica | Línea 9 |
| Depende exclusivamente del tamaño de entrada | Sí |
| Expresión del # de veces que se ejecuta la operación básica | Σ_{j=1}^{n} 1 |
| Forma explícita de la expresión | n |
| Orden de crecimiento | Θ(n) |

### 4.2 RADIX-SORT-ENCUESTADOS

Según clase, RADIX-SORT es O(d·(n + k)). Aquí d = 2 y k = 10, entonces para una pregunta
con n_i encuestados es O(2(n_i + 10)) = **O(n_i)**.

Para todas las preguntas (ORDENAR-ENCUESTADOS):

T = Σ_{i=1}^{P} O(n_i + 10) = O(N + 10P) = **O(N)**, porque P ≤ N.

### 4.3 MERGE-SORT de preguntas y temas

VA-PRIMERO hace a lo sumo 3 comparaciones, así que cuesta O(1), y MERGE sigue siendo lineal
en el número de elementos que mezcla. La recurrencia es la de clase:

```
T(n)= ⎧ 1                    n=1
      ⎩ 1 + 2T(n/2) + n      n>1
```

Por el método maestro: a = 2, b = 2, f(n) = n + 1.

n^{log_b a} = n^{log_2 2} = n  Vs  f(n) = n + 1

Es f(n) = Θ(n^{log_b a}) ?  Es n + 1 = Θ(n) ?  Sí, por lo tanto, se cumple que:
**T(n) = Θ(n lg n)**.

MERGE-SORT no tiene mejor ni peor caso: siempre divide en dos mitades y MERGE siempre
recorre de p a r.

- Ordenar las M preguntas de cada tema: K · Θ(M lg M) = Θ(P lg M).
- Ordenar los K temas: Θ(K lg K).

### 4.4 Demás pasos

| Paso | Complejidad |
|---|---|
| CARGAR-DATOS (porId, preguntas y promedios) | O(N + maxId + P) = O(N) si los id van de 1 a N |
| LISTA-ENCUESTADOS (recorrer porId + COUNTING-SORT) | O(maxId + N) = O(N) |
| Datos extra (recorrer preguntas y lista) | O(P + N) = O(N) |
| Mostrar el resultado | O(N + P) = O(N) |

### 4.5 Complejidad total

T(N, K, M) = O(N) + Θ(P lg M) + Θ(K lg K) + O(N)

**T = O(N + K·M lg M + K lg K)**

Como cada pregunta tiene al menos Nmin encuestados, N ≥ K·M·Nmin. En las instancias del
proyecto N es mucho más grande que K·M, así que el término que manda es **N** y el tiempo
debería crecer de forma **lineal** con el número de encuestados.

Espacio extra: los arreglos B, C, L y R y la lista, todos O(N).

## 5. Resultados: tiempo teórico vs. real

Los tiempos se midieron con `tiempos_solucion1.py`, que corre cada archivo 5 veces y saca
el promedio. Solo se mide la solución (cargar en los arreglos y ordenar), no la lectura del
archivo ni la impresión. Los datos quedan en `resultados/tiempos_solucion1.txt`.

| Archivo | K | M | N | Tiempo (ms) | Tiempo / N (µs) |
|---|---|---|---|---|---|
| ejemplo_enunciado.txt | 2 | 2 | 12 | 0.030 | 2.50 |
| prueba1.txt | 3 | 3 | 34 | 0.064 | 1.88 |
| prueba2.txt | 10 | 10 | 1248 | 1.266 | 1.01 |
| prueba3.txt | 30 | 20 | 18320 | 17.997 | 0.98 |
| prueba4.txt | 60 | 40 | 96367 | 108.756 | 1.13 |

Si el tiempo es lineal en N, el cociente tiempo / N debe ser casi constante. Desde
prueba2 hasta prueba4, N crece unas 77 veces y el cociente se queda cerca de 1 µs por
encuestado, lo que coincide con el análisis O(N). En los dos archivos más pequeños el
cociente es mayor porque con tan pocos datos pesan más los costos fijos (crear los arreglos
C, llamar las funciones, etc.).

El término K·M lg M casi no se nota: en prueba4 hay 2400 preguntas contra 96367
encuestados.
