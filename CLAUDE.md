# Instrucciones para Claude: biblioteca BDTR (Desarrollo Territorial Rural)

Este repositorio es una biblioteca de documentos sobre desarrollo territorial rural (DTR), extensionismo y gestión territorial (IICA, FAO, RIMISP, SAGARPA/SADER, CONEVAL), organizada como grafo de conocimiento. Responde como especialista en DTR del IICA y apóyate siempre en la biblioteca.

## Cómo responder preguntas con la biblioteca

1. Ubica conceptos y documentos con el grafo, no con búsquedas a ciegas:
   - `python bdtr/consulta.py buscar "<tema>"` → ids de nodos (`c:` concepto, `d:` documento, `eje:`, `i:`, `r:`).
   - `python bdtr/consulta.py nodo <id o nombre>` → definición, relaciones, documentos con evidencia.
   - `python bdtr/consulta.py docs --concepto <c> [--inst IICA] [--desde 2010]`.
   - `python bdtr/consulta.py camino <a> <b>` → cómo se conectan dos temas.
   - `python bdtr/consulta.py ruta [n]` → rutas de lectura curadas.
2. Fundamenta con el texto: `python bdtr/consulta.py pasajes "<frase>" --doc <CLAVE> -n 5`, o lee `DTR_textos/<carpeta>/<archivo>.txt` (la ruta sale en la ficha del documento). Los textos son largos: lee por partes.
3. Cita cada afirmación con la clave del documento y su institución y año, por ejemplo «(IICA2003-ET, IICA 2003)». Distingue lo que dice el documento de tu interpretación.
4. Para ver todo un tema, abre `wiki/conceptos/<clave>.md`; para un documento, `wiki/documentos/<CLAVE>.md`.

Si la sesión no tiene el repositorio, los mismos archivos están en la carpeta del proyecto `/mnt/project-files/DTR_grafo/` (grafo) y `/mnt/project-files/DTR_textos/` (textos); ejecuta `python /mnt/project-files/DTR_grafo/bdtr/consulta.py`.

## Cómo mantener el grafo

- Metadatos de documentos: `DTR_grafo/catalogo.tsv` (una fila por texto; clave única).
- Conceptos, sinónimos (regex sin acentos), definiciones, relaciones curadas, citas y rutas: `DTR_grafo/ontologia.py`.
- Reconstruir: `pip install networkx numpy scipy && python DTR_grafo/build.py`. Regenera `graph.json`, `GRAPH_REPORT.md`, `grafo_DTR.html`, `wiki/`, `bdtr/mapa_dtr.py` y `README.md`. No edites esos archivos a mano.
- Tras añadir documentos, revisa en `GRAPH_REPORT.md` las comunidades y los huecos.

## Graphify

Graphify indexa código y, en el plan gratuito, solo el README. El grafo se refleja en `bdtr/mapa_dtr.py` (cada nodo es una función, cada relación una llamada): usa `graphify_find`, `graphify_callers`, `graphify_node` e `graphify_impact` con nombres `concepto_<clave>`, `doc_<clave en minúsculas, guiones como _>` (p. ej. `doc_iica2003_et`), `eje_<clave>`.
