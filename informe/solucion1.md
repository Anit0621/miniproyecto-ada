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
