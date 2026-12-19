# BDTR · Biblioteca y grafo de conocimiento del Desarrollo Territorial Rural

Biblioteca especializada en **desarrollo territorial rural (DTR)**, **extensionismo** y **gestión territorial**, con énfasis en el enfoque territorial del **IICA**, la experiencia de **FAO** (PESA, DTPN, escuelas de campo) y la política rural de **México** (LDRS, consejos de desarrollo rural, Estrategia de Desarrollo Territorial, Red GTD, Producción para el Bienestar).

La biblioteca está organizada como un **grafo de conocimiento**: documentos, conceptos, ejes, instituciones, lugares y rutas de lectura conectados por relaciones con evidencia textual.

> _Este README se genera con `python DTR_grafo/build.py`. Edita `DTR_grafo/README_cabecera.md`, `DTR_grafo/catalogo.tsv` u `DTR_grafo/ontologia.py` y vuelve a construir._

## Cómo navegar

| Quiero… | Abre |
|---|---|
| Explorar el mapa interactivo (búsqueda, filtros, vecindarios, caminos entre nodos) | [`DTR_grafo/grafo_DTR.html`](DTR_grafo/grafo_DTR.html) (descárgalo y ábrelo en el navegador; funciona sin internet) |
| Leer por temas, con definiciones y evidencias | [`wiki/README.md`](wiki/README.md) |
| Seguir un recorrido de estudio | [`wiki/rutas.md`](wiki/rutas.md) |
| Ver el análisis del grafo (núcleos, comunidades, puentes, huecos) | [`DTR_grafo/GRAPH_REPORT.md`](DTR_grafo/GRAPH_REPORT.md) |
| Consultar desde la terminal o desde el chat con Claude | `python bdtr/consulta.py --help` (ver abajo) |
| Usar el grafo en otro programa (networkx, Gephi, D3, Graphify) | [`DTR_grafo/graph.json`](DTR_grafo/graph.json) |
| Leer el texto completo de un documento | carpeta [`DTR_textos/`](DTR_textos/) |

## Estructura del repositorio

```
DTR/                 PDFs originales y scripts de descarga (Windows)
DTR_textos/          texto extraído de cada PDF, por carpeta temática (01 a 05)
DTR_grafo/
  catalogo.tsv       ficha curada de cada documento (institución, año, autores, tipo, escala, resumen)
  ontologia.py       ejes, conceptos (con sinónimos y definiciones), relaciones curadas, citas y rutas
  build.py           construye todo lo demás
  graph.json         grafo node-link (networkx / D3 / Graphify)
  grafo_DTR.html     navegador interactivo
  GRAPH_REPORT.md    informe analítico
wiki/                una página Markdown por concepto, documento, institución y eje
bdtr/
  consulta.py        consultas por terminal o chat (solo biblioteca estándar)
  mapa_dtr.py        espejo del grafo como código Python, para Graphify
CLAUDE.md            instrucciones para que Claude use la biblioteca en el chat
```

## Modelo del grafo

- **Nodos:** `d:` documento (clave del catálogo) · `c:` concepto · `eje:` dimensión · `i:` institución · `l:` lugar · `r:` ruta de lectura.
- **Relaciones:** `trata` (documento→concepto, con número de menciones y fragmento de evidencia) · `cita_o_dialoga_con` (documento→documento) · `similar_a` (similitud léxica tf-idf) · `publicado_por` · `se_ubica_en` · `pertenece_a` (concepto→eje) · `incluye_lectura` (ruta→documento) · más de 60 relaciones conceptuales curadas (p. ej. `ldrs —crea→ consejos_drs`, `pesa —es_operado_por→ adr`, `siget —operacionaliza→ ciclo_gestion`).
- **Confianza:** `EXTRACTED` (detectado en el texto, con evidencia), `CURATED` (ontología y catálogo experto), `INFERRED` (similitud o cita probable).
- **Ejes:** las cuatro dimensiones del enfoque territorial del IICA (económica, social, ambiental, político-institucional) más fundamentos, extensionismo y capacidades, ciclo de gestión, y políticas y programas.

## Usar la biblioteca en el chat con Claude

Pide en lenguaje natural; Claude usa `bdtr/consulta.py` y cita los documentos por su clave. Ejemplos:

- «¿Qué documentos de BDTR explican el enfoque territorial del IICA? Dame una ruta de lectura.»
- «Compara cómo tratan la participación el DTPN de FAO y el SiGET del IICA, con citas.»
- «¿Qué relación hay entre el extensionismo y los consejos municipales de desarrollo rural?»
- «Busca en los textos qué se dice sobre las Agencias de Desarrollo Rural del PESA.»

Comandos directos:

```bash
python bdtr/consulta.py resumen
python bdtr/consulta.py buscar "agencias de desarrollo"
python bdtr/consulta.py nodo "enfoque territorial"
python bdtr/consulta.py docs --concepto pesa
python bdtr/consulta.py camino c:extensionismo c:consejos_drs
python bdtr/consulta.py ruta 3
python bdtr/consulta.py pasajes "consejo municipal" --doc IICA2005-MX
```

## Usar la biblioteca en Graphify

Graphify indexa el código del repositorio (y, en el plan gratuito, solo el README entre los documentos). Por eso el grafo también se publica como código en [`bdtr/mapa_dtr.py`](bdtr/mapa_dtr.py): **cada nodo es una función y cada relación es una llamada**, con la ficha del nodo en su docstring.

- `graphify_find("concepto_enfoque_territorial")` → definición del concepto y documentos principales.
- `graphify_callers("concepto_adr")` → documentos y conceptos que apuntan a las ADR.
- `graphify_node("doc_iica2003_et")` → ficha del documento y los conceptos que trata.
- `graphify_impact("concepto_extensionismo")` → todo lo que depende del extensionismo en la biblioteca.
- `query_graph("¿cómo se relaciona la LDRS con la planeación territorial?")`.

Nombres: `eje_<clave>`, `concepto_<clave>`, `doc_<clave en minúsculas>` (guiones como `_`, p. ej. `doc_iica2003_et`), `institucion_<slug>`, `ruta_<nombre>`.

## Actualizar la biblioteca

1. Añade el PDF en `DTR/<carpeta>/` y su texto en `DTR_textos/<carpeta>/`.
2. Añade una fila en `DTR_grafo/catalogo.tsv` (si no, el documento entra con metadatos mínimos y un aviso).
3. Opcional: nuevos conceptos, sinónimos, relaciones o rutas en `DTR_grafo/ontologia.py`.
4. `pip install networkx numpy scipy` y `python DTR_grafo/build.py`.

Pendientes conocidos: dos PDFs escaneados sin texto (`IICA-RAR`, `FAO2016-ATERP`) necesitan OCR para entrar al grafo.

