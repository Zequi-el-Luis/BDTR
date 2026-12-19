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


## Mapa de conceptos por eje

### Fundamentos del enfoque territorial

_Qué es el territorio rural y por qué gestionarlo de forma integral: multidimensionalidad, multisectorialidad, cohesión territorial y articulación rural-urbana (IICA 2003)._

- **[Enfoque territorial](wiki/conceptos/enfoque_territorial.md)** (`concepto_enfoque_territorial`) — Visión del desarrollo rural que toma el territorio (y no el sector agrícola) como unidad de gestión, integrando dimensiones económica, social, ambiental y político-institucional. Leer: [FAO2019-DTR](wiki/documentos/FAO2019-DTR.md); [CAN2012-MOD](wiki/documentos/CAN2012-MOD.md); [FAO2015-IR](wiki/documentos/FAO2015-IR.md)
- **[Territorio rural](wiki/conceptos/territorio.md)** (`concepto_territorio`) — Espacio con identidad, construido socialmente, donde interactúan actores, instituciones, recursos y actividades económicas; unidad de planeación del DTR. Leer: [FAO2015-IR](wiki/documentos/FAO2015-IR.md); [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md); [IICA2008-SEPUL](wiki/documentos/IICA2008-SEPUL.md)
- **[Desarrollo rural sostenible](wiki/conceptos/desarrollo_sostenible.md)** (`concepto_desarrollo_sostenible`) — Desarrollo que equilibra crecimiento, equidad y conservación; en México se institucionaliza como desarrollo rural sustentable (LDRS). Leer: [IICA2008-SEPUL](wiki/documentos/IICA2008-SEPUL.md); [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md)
- **[Cohesión social y territorial](wiki/conceptos/cohesion_territorial.md)** (`concepto_cohesion_territorial`) — Objetivo de reducir brechas entre territorios y grupos sociales, para que todos accedan a oportunidades y servicios. Leer: [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [IICA2003-ET](wiki/documentos/IICA2003-ET.md)
- **[Multidimensionalidad](wiki/conceptos/multidimensionalidad.md)** (`concepto_multidimensionalidad`) — Principio IICA: el desarrollo territorial se analiza y gestiona a la vez en sus dimensiones económica, sociocultural, ambiental y político-institucional, con políticas multisectoriales. Leer: [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [IICA2003-ET](wiki/documentos/IICA2003-ET.md); [IICA2008-SEPUL](wiki/documentos/IICA2008-SEPUL.md)
- **[Vínculos rural-urbanos y nueva ruralidad](wiki/conceptos/rural_urbano.md)** (`concepto_rural_urbano`) — Reconoce la interdependencia entre campo y ciudades pequeñas e intermedias, y la diversificación de las economías rurales. Leer: [FAO2019-DTR](wiki/documentos/FAO2019-DTR.md); [RIMISP2004-DTR](wiki/documentos/RIMISP2004-DTR.md); [IICA2003-ET](wiki/documentos/IICA2003-ET.md)
- **[Capitales del territorio](wiki/conceptos/capitales_territoriales.md)** (`concepto_capitales_territoriales`) — Dotación de capital humano, social, natural, físico y financiero sobre la que se construyen las estrategias de desarrollo y los medios de vida. Leer: [IICA2003-ET](wiki/documentos/IICA2003-ET.md); [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [AGER2020-ADR](wiki/documentos/AGER2020-ADR.md)
- **[Identidad territorial](wiki/conceptos/identidad_territorial.md)** (`concepto_identidad_territorial`) — Rasgos culturales, históricos y productivos que cohesionan un territorio y pueden valorizarse económicamente. Leer: [CAN2012-MOD](wiki/documentos/CAN2012-MOD.md); [CIDES2009-ENF](wiki/documentos/CIDES2009-ENF.md); [IICA2008-SEPUL](wiki/documentos/IICA2008-SEPUL.md)

### Dimensión político-institucional

_Gobernanza, institucionalidad, participación y concertación entre actores públicos, privados y sociales del territorio._

- **[Gobierno municipal](wiki/conceptos/municipio.md)** (`concepto_municipio`) — Nivel de gobierno más cercano al territorio; actor clave de la planeación y de la gestión de la SAN. Leer: [FAO2022-MUNSAN](wiki/documentos/FAO2022-MUNSAN.md); [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md); [IICA2005-MX](wiki/documentos/IICA2005-MX.md)
- **[Actores territoriales y alianzas](wiki/conceptos/actores_territoriales.md)** (`concepto_actores_territoriales`) — Personas, organizaciones e instituciones con intereses en el territorio, y las alianzas entre ellas. Leer: [IICA2017-SIGET4](wiki/documentos/IICA2017-SIGET4.md); [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md); [FAO2019-DTR](wiki/documentos/FAO2019-DTR.md)
- **[Institucionalidad y transformación institucional](wiki/conceptos/institucionalidad.md)** (`concepto_institucionalidad`) — Conjunto de organizaciones y reglas; en Schejtman-Berdegué, la transformación institucional acompaña a la productiva para que el crecimiento sea incluyente. Leer: [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [IICA2003-ET](wiki/documentos/IICA2003-ET.md); [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md)
- **[Participación social](wiki/conceptos/participacion.md)** (`concepto_participacion`) — Involucramiento efectivo de la población y sus organizaciones en el diagnóstico, la decisión y el control de las acciones de desarrollo. Leer: [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md); [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md); [FAO2014-DIP3](wiki/documentos/FAO2014-DIP3.md)
- **[Descentralización y federalismo](wiki/conceptos/descentralizacion.md)** (`concepto_descentralizacion`) — Transferencia de funciones y recursos a gobiernos subnacionales y locales. Leer: [RIMISP2004-DTR](wiki/documentos/RIMISP2004-DTR.md); [IICA2010-EXTSAN](wiki/documentos/IICA2010-EXTSAN.md); [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md)
- **[Concertación y negociación](wiki/conceptos/concertacion.md)** (`concepto_concertacion`) — Construcción de acuerdos entre actores con intereses distintos; núcleo del enfoque DTPN de la FAO. Leer: [FAO2013-DTPN](wiki/documentos/FAO2013-DTPN.md); [FAO2005-DTPN](wiki/documentos/FAO2005-DTPN.md); [IICA2017-SIGET4](wiki/documentos/IICA2017-SIGET4.md)
- **[Gobernanza territorial](wiki/conceptos/gobernanza.md)** (`concepto_gobernanza`) — Reglas, espacios y prácticas mediante los cuales los actores de un territorio deciden, coordinan y rinden cuentas sobre su desarrollo. Leer: [AGER2020-ADR](wiki/documentos/AGER2020-ADR.md); [FAO2013-DTPN](wiki/documentos/FAO2013-DTPN.md); [IICA2017-SIGET5](wiki/documentos/IICA2017-SIGET5.md)
- **[Consejos de desarrollo rural sustentable](wiki/conceptos/consejos_drs.md)** (`concepto_consejos_drs`) — Instancias de participación creadas por la LDRS (municipal, distrital, estatal, nacional) para planear y concertar el desarrollo rural. Leer: [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md); [IICA2005-MX](wiki/documentos/IICA2005-MX.md); [IICA2011-EDT](wiki/documentos/IICA2011-EDT.md)
- **[Organización y asociatividad](wiki/conceptos/organizacion_productores.md)** (`concepto_organizacion_productores`) — Formas asociativas de productores y comunidades para producir, comercializar y gestionar. Leer: [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [RIMISP2018-MOD](wiki/documentos/RIMISP2018-MOD.md); [FAO2016-COM](wiki/documentos/FAO2016-COM.md)
- **[Capital social](wiki/conceptos/capital_social.md)** (`concepto_capital_social`) — Redes, normas y confianza que facilitan la acción colectiva en el territorio. Leer: [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md); [IICA2003-ET](wiki/documentos/IICA2003-ET.md); [FAO2005-DTPN](wiki/documentos/FAO2005-DTPN.md)

### Dimensión económica

_Economía territorial: agricultura familiar, cadenas de valor, mercados, empleo rural no agrícola y transformación productiva._

- **[Agricultura familiar](wiki/conceptos/agricultura_familiar.md)** (`concepto_agricultura_familiar`) — Producción gestionada por la familia con mano de obra predominantemente familiar; sujeto central de las políticas DTR en ALC. Leer: [FAO2015-IR](wiki/documentos/FAO2015-IR.md); [FAO2016-COM](wiki/documentos/FAO2016-COM.md); [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md)
- **[Ganadería y silvopastoril](wiki/conceptos/ganaderia.md)** (`concepto_ganaderia`) — Sistemas pecuarios y silvopastoriles; incluye el modelo GGAVATT de extensión pecuaria. Leer: [FAO2015-ECASILVO](wiki/documentos/FAO2015-ECASILVO.md); [SAGARPA2012-UTEP](wiki/documentos/SAGARPA2012-UTEP.md); [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md)
- **[Café](wiki/conceptos/cafe.md)** (`concepto_cafe`) — Cadena productiva emblemática de la agricultura familiar mesoamericana. Leer: [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [IICA2013-CAFE](wiki/documentos/IICA2013-CAFE.md); [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md)
- **[Cadenas de valor y sistemas producto](wiki/conceptos/cadenas_valor.md)** (`concepto_cadenas_valor`) — Articulación de eslabones de producción, transformación y comercialización; en México, «sistemas producto». Leer: [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md); [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [FAO2015-IR](wiki/documentos/FAO2015-IR.md)
- **[Pequeños productores](wiki/conceptos/pequenos_productores.md)** (`concepto_pequenos_productores`) — Unidades productivas de escala reducida, población objetivo de PESA, extensionismo y Producción para el Bienestar. Leer: [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md); [FAO2015-PESAMET](wiki/documentos/FAO2015-PESAMET.md); [IICA2018-OFDEM](wiki/documentos/IICA2018-OFDEM.md)
- **[Mercados y comercialización](wiki/conceptos/mercados.md)** (`concepto_mercados`) — Vinculación de productores con compradores y circuitos de comercialización. Leer: [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md); [SADER2026-PS](wiki/documentos/SADER2026-PS.md); [IICA2026-DIGITAL](wiki/documentos/IICA2026-DIGITAL.md)
- **[Proyectos productivos](wiki/conceptos/proyectos_productivos.md)** (`concepto_proyectos_productivos`) — Inversiones concretas en unidades productivas o grupos, usualmente financiadas por programas públicos. Leer: [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md); [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [IICA2018-OFDEM](wiki/documentos/IICA2018-OFDEM.md)
- **[Transformación productiva](wiki/conceptos/transformacion_productiva.md)** (`concepto_transformacion_productiva`) — Articulación competitiva y sustentable de la economía del territorio con mercados dinámicos (Schejtman-Berdegué). Leer: [RIMISP2004-DTR](wiki/documentos/RIMISP2004-DTR.md); [FAO2011-ECA](wiki/documentos/FAO2011-ECA.md); [CIDES2009-ENF](wiki/documentos/CIDES2009-ENF.md)
- **[Empleo e ingreso rural no agrícola](wiki/conceptos/empleo_no_agricola.md)** (`concepto_empleo_no_agricola`) — Fuentes de ingreso rural fuera de la agricultura: servicios, turismo, agroindustria, comercio. Leer: [FAO2019-DTR](wiki/documentos/FAO2019-DTR.md); [IICA2006-PROSP](wiki/documentos/IICA2006-PROSP.md); [RIMISP2004-DTR](wiki/documentos/RIMISP2004-DTR.md)
- **[Financiamiento rural](wiki/conceptos/financiamiento.md)** (`concepto_financiamiento`) — Acceso a crédito, ahorro y servicios financieros en el medio rural. Leer: [IICA2018-OFDEM](wiki/documentos/IICA2018-OFDEM.md); [FAO2016-COM](wiki/documentos/FAO2016-COM.md); [IICA2006-PROSP](wiki/documentos/IICA2006-PROSP.md)

### Dimensión social y de bienestar

_Pobreza, seguridad alimentaria y nutricional, inclusión de mujeres, jóvenes y pueblos indígenas._

- **[Pobreza rural](wiki/conceptos/pobreza.md)** (`concepto_pobreza`) — Carencias de ingreso y derechos en el medio rural; criterio de focalización de muchas políticas. Leer: [FAO2013-POB](wiki/documentos/FAO2013-POB.md); [FAO2015-IR](wiki/documentos/FAO2015-IR.md); [IICA2006-PROSP](wiki/documentos/IICA2006-PROSP.md)
- **[Seguridad alimentaria y nutricional](wiki/conceptos/seguridad_alimentaria.md)** (`concepto_seguridad_alimentaria`) — Acceso físico y económico de todas las personas, en todo momento, a alimentos suficientes, inocuos y nutritivos (FAO); eje del PESA. Leer: [FAO2012-SANMUN](wiki/documentos/FAO2012-SANMUN.md); [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md); [FAO2022-MUNSAN](wiki/documentos/FAO2022-MUNSAN.md)
- **[Nutrición y alimentación](wiki/conceptos/nutricion.md)** (`concepto_nutricion`) — Dimensión del consumo y aprovechamiento biológico de los alimentos. Leer: [FAO2022-MUNSAN](wiki/documentos/FAO2022-MUNSAN.md); [FAO2012-SANMUN](wiki/documentos/FAO2012-SANMUN.md); [FAO2013-PANSAN](wiki/documentos/FAO2013-PANSAN.md)
- **[Pueblos indígenas](wiki/conceptos/pueblos_indigenas.md)** (`concepto_pueblos_indigenas`) — Pueblos y comunidades indígenas, con derechos territoriales y formas propias de organización. Leer: [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md); [IICA2005-MX](wiki/documentos/IICA2005-MX.md); [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md)
- **[Género y mujeres rurales](wiki/conceptos/genero.md)** (`concepto_genero`) — Inclusión y empoderamiento de las mujeres rurales en la producción, la organización y la toma de decisiones. Leer: [FAO2015-IR](wiki/documentos/FAO2015-IR.md); [RIMISP2018-MOD](wiki/documentos/RIMISP2018-MOD.md); [IICA2006-PROSP](wiki/documentos/IICA2006-PROSP.md)
- **[Traspatio y hogar saludable](wiki/conceptos/traspatio.md)** (`concepto_traspatio`) — Estrategia PESA de producción de alimentos y mejora de la vivienda a nivel del hogar. Leer: [FAO2014-DIP5](wiki/documentos/FAO2014-DIP5.md); [FAO2022-ECASAN](wiki/documentos/FAO2022-ECASAN.md); [FAO2014-PESAEXP](wiki/documentos/FAO2014-PESAEXP.md)
- **[Juventud rural](wiki/conceptos/juventud.md)** (`concepto_juventud`) — Jóvenes rurales y relevo generacional en la agricultura y el territorio. Leer: [INCA2021-PI](wiki/documentos/INCA2021-PI.md); [FAO2012-SANMUN](wiki/documentos/FAO2012-SANMUN.md); [FAO2014-DIP1](wiki/documentos/FAO2014-DIP1.md)
- **[Escala ELCSA](wiki/conceptos/elcsa.md)** (`concepto_elcsa`) — Escala Latinoamericana y Caribeña de Seguridad Alimentaria: instrumento de medición de experiencias de hambre en hogares. Leer: [FAO2012-ELCSA](wiki/documentos/FAO2012-ELCSA.md); [FAO2013-PANSAN](wiki/documentos/FAO2013-PANSAN.md)

### Dimensión ambiental

_Gestión sostenible de recursos naturales, agua, suelo, bosques y adaptación al cambio climático._

- **[Gestión forestal comunitaria](wiki/conceptos/forestal.md)** (`concepto_forestal`) — Manejo de bosques, a menudo comunitario o ejidal, y extensión silvícola. Leer: [CH2022-FOREST](wiki/documentos/CH2022-FOREST.md); [FAO2012-HUANACO](wiki/documentos/FAO2012-HUANACO.md); [RIMISP2009-CAT](wiki/documentos/RIMISP2009-CAT.md)
- **[Agroecología](wiki/conceptos/agroecologia.md)** (`concepto_agroecologia`) — Producción basada en procesos ecológicos y saberes locales. Leer: [FAO2011-ECA](wiki/documentos/FAO2011-ECA.md); [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md); [FAO2022-ECASAN](wiki/documentos/FAO2022-ECASAN.md)
- **[Gestión de recursos naturales](wiki/conceptos/recursos_naturales.md)** (`concepto_recursos_naturales`) — Uso y conservación de los recursos naturales como base del desarrollo territorial. Leer: [IICA2003-ET](wiki/documentos/IICA2003-ET.md); [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md); [RIMISP2009-CAT](wiki/documentos/RIMISP2009-CAT.md)
- **[Cambio climático y resiliencia](wiki/conceptos/cambio_climatico.md)** (`concepto_cambio_climatico`) — Adaptación, mitigación y gestión de riesgos climáticos en territorios rurales. Leer: [FAO2015-IR](wiki/documentos/FAO2015-IR.md); [SADER2026-PS](wiki/documentos/SADER2026-PS.md); [FAO2022-MUNSAN](wiki/documentos/FAO2022-MUNSAN.md)
- **[Agua y suelo](wiki/conceptos/agua_suelo.md)** (`concepto_agua_suelo`) — Obras y prácticas de conservación de suelo y agua (COUSSA en México). Leer: [FAO2014-DIP5](wiki/documentos/FAO2014-DIP5.md); [TLAX2016-PESA](wiki/documentos/TLAX2016-PESA.md); [FAO2014-DIP4](wiki/documentos/FAO2014-DIP4.md)

### Extensionismo y desarrollo de capacidades

_Servicios de asistencia técnica y extensión rural, innovación y gestión del conocimiento._

- **[Extensionismo rural](wiki/conceptos/extensionismo.md)** (`concepto_extensionismo`) — Servicio que acompaña a productores y comunidades para innovar, organizarse y mejorar sus medios de vida. Leer: [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md); [SAGARPA2017-CHIS](wiki/documentos/SAGARPA2017-CHIS.md); [IICA2021-ATER40](wiki/documentos/IICA2021-ATER40.md)
- **[Perfil del extensionista / agente de desarrollo](wiki/conceptos/extensionistas.md)** (`concepto_extensionistas`) — Profesional que presta servicios de extensión y desarrollo; perfil, competencias y condiciones laborales. Leer: [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md); [SAGARPA2017-CHIS](wiki/documentos/SAGARPA2017-CHIS.md); [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md)
- **[Asistencia técnica](wiki/conceptos/asistencia_tecnica.md)** (`concepto_asistencia_tecnica`) — Servicio profesional orientado a resolver problemas técnico-productivos; en el modelo ATER se integra con la extensión. Leer: [IICA2021-ATER40](wiki/documentos/IICA2021-ATER40.md); [IICA2017-DVE](wiki/documentos/IICA2017-DVE.md); [IICA2026-DIGITAL](wiki/documentos/IICA2026-DIGITAL.md)
- **[Escuelas de campo (ECA)](wiki/conceptos/escuelas_campo.md)** (`concepto_escuelas_campo`) — Método FAO de aprendizaje grupal por descubrimiento en la parcela, guiado por un facilitador. Leer: [FAO2022-ECASAN](wiki/documentos/FAO2022-ECASAN.md); [FAO2009-ECA](wiki/documentos/FAO2009-ECA.md); [FAO2011-ECA](wiki/documentos/FAO2011-ECA.md)
- **[Innovación](wiki/conceptos/innovacion.md)** (`concepto_innovacion`) — Introducción de cambios técnicos, organizativos o institucionales que generan valor en el territorio. Leer: [FAO2016-COM](wiki/documentos/FAO2016-COM.md); [IICA2017-EXTTER](wiki/documentos/IICA2017-EXTTER.md); [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md)
- **[Desarrollo de capacidades](wiki/conceptos/desarrollo_capacidades.md)** (`concepto_desarrollo_capacidades`) — Procesos de aprendizaje que amplían las capacidades humanas, organizativas e institucionales. Leer: [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md); [INCA2021-PI](wiki/documentos/INCA2021-PI.md); [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md)
- **[CECS y centros de seguimiento](wiki/conceptos/cecs.md)** (`concepto_cecs`) — Centros Estatales de Capacitación y Seguimiento de la Calidad de los Servicios Profesionales (México). Leer: [SAGARPA-CECS](wiki/documentos/SAGARPA-CECS.md); [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md); [IICA2013-CASOS](wiki/documentos/IICA2013-CASOS.md)
- **[Transferencia de tecnología](wiki/conceptos/transferencia_tecnologia.md)** (`concepto_transferencia_tecnologia`) — Modelo lineal de difusión de tecnologías; criticado y complementado por enfoques de innovación y participación. Leer: [OCDE2011-EXT](wiki/documentos/OCDE2011-EXT.md); [FAO2016-SUR](wiki/documentos/FAO2016-SUR.md); [CH2022-FOREST](wiki/documentos/CH2022-FOREST.md)
- **[Extensión digital y TIC](wiki/conceptos/extension_digital.md)** (`concepto_extension_digital`) — Uso de tecnologías digitales y móviles para prestar servicios de extensión. Leer: [IICA2026-DIGITAL](wiki/documentos/IICA2026-DIGITAL.md); [IICA2017-DVE](wiki/documentos/IICA2017-DVE.md); [FAO2016-COM](wiki/documentos/FAO2016-COM.md)
- **[Gestión del conocimiento y redes](wiki/conceptos/gestion_conocimiento.md)** (`concepto_gestion_conocimiento`) — Generación, intercambio y uso del conocimiento entre actores; redes como la Red GTD. Leer: [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md); [IICA2017-DVE](wiki/documentos/IICA2017-DVE.md); [INCA2021-PI](wiki/documentos/INCA2021-PI.md)
- **[De productor a productor](wiki/conceptos/productor_a_productor.md)** (`concepto_productor_a_productor`) — Extensión horizontal en la que productores experimentados enseñan a otros. Leer: [IICA2013-CAFE](wiki/documentos/IICA2013-CAFE.md); [IICA2018-OFDEM](wiki/documentos/IICA2018-OFDEM.md); [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md)

### Ciclo de gestión territorial y métodos

_Diagnóstico, planeación, facilitación, ejecución, seguimiento, evaluación y sistematización._

- **[Indicadores](wiki/conceptos/indicadores.md)** (`concepto_indicadores`) — Variables que miden avance; incluye índices como el de desarrollo sostenible del IICA (biograma). Leer: [INCA2021-PI](wiki/documentos/INCA2021-PI.md); [TLAX2016-PESA](wiki/documentos/TLAX2016-PESA.md); [SAGARPA2012-UTEP](wiki/documentos/SAGARPA2012-UTEP.md)
- **[Facilitación](wiki/conceptos/facilitacion.md)** (`concepto_facilitacion`) — Rol de acompañar procesos grupales de diálogo, aprendizaje y decisión sin imponer soluciones. Leer: [FAO2009-ECA](wiki/documentos/FAO2009-ECA.md); [FAO2013-DTPN](wiki/documentos/FAO2013-DTPN.md); [FAO2015-ECASILVO](wiki/documentos/FAO2015-ECASILVO.md)
- **[Ciclo de gestión territorial](wiki/conceptos/ciclo_gestion.md)** (`concepto_ciclo_gestion`) — Secuencia diagnóstico–visión–plan–ejecución–seguimiento–aprendizaje con que los actores conducen el desarrollo de su territorio (SiGET). Leer: [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md); [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md); [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md)
- **[Promoción comunitaria](wiki/conceptos/promocion_comunitaria.md)** (`concepto_promocion_comunitaria`) — Trabajo de animación y organización comunitaria realizado por promotores locales. Leer: [FAO2014-DIP1](wiki/documentos/FAO2014-DIP1.md); [FAO2014-DIP6](wiki/documentos/FAO2014-DIP6.md); [FAO2014-DIP5](wiki/documentos/FAO2014-DIP5.md)
- **[Focalización y selección de territorios](wiki/conceptos/focalizacion.md)** (`concepto_focalizacion`) — Criterios para decidir dónde y con quién intervenir. Leer: [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md); [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md); [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md)
- **[Sistematización de experiencias](wiki/conceptos/sistematizacion.md)** (`concepto_sistematizacion`) — Reconstrucción crítica de experiencias para extraer aprendizajes y buenas prácticas. Leer: [FAO2004-SIST](wiki/documentos/FAO2004-SIST.md); [FAO2012-SANMUN](wiki/documentos/FAO2012-SANMUN.md); [IICA2013-CAFE](wiki/documentos/IICA2013-CAFE.md)
- **[Seguimiento y evaluación](wiki/conceptos/monitoreo_evaluacion.md)** (`concepto_monitoreo_evaluacion`) — Medición de procesos, resultados e impactos para rendir cuentas y aprender. Leer: [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md); [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md); [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md)
- **[Plan / agenda de desarrollo territorial](wiki/conceptos/plan_territorial.md)** (`concepto_plan_territorial`) — Instrumento que plasma la visión y la cartera de proyectos del territorio (p. ej., PMDRS). Leer: [FAO2012-HUANACO](wiki/documentos/FAO2012-HUANACO.md); [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md); [IICA2017-SIGET4](wiki/documentos/IICA2017-SIGET4.md)
- **[Diagnóstico participativo](wiki/conceptos/diagnostico_participativo.md)** (`concepto_diagnostico_participativo`) — Análisis colectivo de la situación del territorio o comunidad con herramientas participativas. Leer: [FAO2008-DRP](wiki/documentos/FAO2008-DRP.md); [FAO2009-ECA](wiki/documentos/FAO2009-ECA.md); [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md)
- **[Planeación participativa](wiki/conceptos/planeacion_participativa.md)** (`concepto_planeacion_participativa`) — Definición colectiva de visión, objetivos y acciones del desarrollo. Leer: [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md); [FAO2015-PESAMET](wiki/documentos/FAO2015-PESAMET.md); [RIMISP2009-CAT](wiki/documentos/RIMISP2009-CAT.md)

### Políticas, programas e instituciones

_Marco legal, programas públicos y organismos que impulsan el DTR._

- **[PESA](wiki/conceptos/pesa.md)** (`concepto_pesa`) — Programa/Proyecto Estratégico de Seguridad Alimentaria (FAO-SAGARPA, 2002-2019): ADR, promoción comunitaria y proyectos en zonas marginadas. Leer: [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md); [EA2017-PESA](wiki/documentos/EA2017-PESA.md); [FAO2014-PESAEXP](wiki/documentos/FAO2014-PESAEXP.md)
- **[Política pública rural](wiki/conceptos/politica_publica.md)** (`concepto_politica_publica`) — Decisiones y programas públicos orientados al desarrollo rural. Leer: [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md); [FAO2013-POB](wiki/documentos/FAO2013-POB.md); [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md)
- **[Agencias de Desarrollo Rural (ADR)](wiki/conceptos/adr.md)** (`concepto_adr`) — Equipos técnicos que operan la metodología PESA en las microrregiones. Leer: [AGER2020-ADR](wiki/documentos/AGER2020-ADR.md); [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md); [FAO2014-PESAEXP](wiki/documentos/FAO2014-PESAEXP.md)
- **[Estrategia de Desarrollo Territorial (EDT/EDTR)](wiki/conceptos/estrategia_desarrollo_territorial.md)** (`concepto_estrategia_desarrollo_territorial`) — Estrategia mexicana de gestión territorial impulsada por SAGARPA-INCA Rural con apoyo IICA (2008-2012). Leer: [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md); [IICA2011-EDT](wiki/documentos/IICA2011-EDT.md); [IICA2012-EXTGT](wiki/documentos/IICA2012-EXTGT.md)
- **[Reglas de operación](wiki/conceptos/reglas_operacion.md)** (`concepto_reglas_operacion`) — Norma anual que define población objetivo, apoyos y procedimientos de un programa federal. Leer: [SADER2026-ROP](wiki/documentos/SADER2026-ROP.md); [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md); [SAGARPA2017-CHIS](wiki/documentos/SAGARPA2017-CHIS.md)
- **[Ley de Desarrollo Rural Sustentable](wiki/conceptos/ldrs.md)** (`concepto_ldrs`) — Ley mexicana (2001) que crea los consejos de DRS, el PEC y la planeación territorial del desarrollo rural. Leer: [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md); [IICA2005-MX](wiki/documentos/IICA2005-MX.md); [INCA2021-PI](wiki/documentos/INCA2021-PI.md)
- **[Componente de extensionismo (SAGARPA)](wiki/conceptos/componente_extensionismo.md)** (`concepto_componente_extensionismo`) — Componente federal de capacidades y extensionismo rural (2011-2018) evaluado en varios estados. Leer: [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md); [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md); [SAGARPA2017-CHIS](wiki/documentos/SAGARPA2017-CHIS.md)
- **[Red GTD](wiki/conceptos/red_gtd.md)** (`concepto_red_gtd`) — Red de Gestión Territorial para el Desarrollo Rural de México: red de conocimiento de técnicos y académicos. Leer: [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md); [IICA2012-EXTGT](wiki/documentos/IICA2012-EXTGT.md); [IICA2011-EDT](wiki/documentos/IICA2011-EDT.md)
- **[UTE / UTEP](wiki/conceptos/ute.md)** (`concepto_ute`) — Unidades Técnicas Especializadas que dieron soporte metodológico al extensionismo por sistema producto. Leer: [SAGARPA2012-UTEP](wiki/documentos/SAGARPA2012-UTEP.md); [SAGARPA-CECS](wiki/documentos/SAGARPA-CECS.md); [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md)
- **[Programa Especial Concurrente (PEC)](wiki/conceptos/pec.md)** (`concepto_pec`) — Instrumento de la LDRS que concurre los presupuestos de todas las dependencias federales hacia el medio rural. Leer: [IICA2013-CASOS](wiki/documentos/IICA2013-CASOS.md); [IICA2011-EDT](wiki/documentos/IICA2011-EDT.md); [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md)
- **[Producción para el Bienestar](wiki/conceptos/produccion_bienestar.md)** (`concepto_produccion_bienestar`) — Programa federal (2019-) de apoyos directos a pequeños productores con acompañamiento técnico. Leer: [SADER2026-ROP](wiki/documentos/SADER2026-ROP.md); [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md); [SADER2026-PS](wiki/documentos/SADER2026-PS.md)
- **[SiGET (IICA)](wiki/conceptos/siget.md)** (`concepto_siget`) — Sistema de Gestión Estratégica para el Desarrollo Territorial y la Agricultura Familiar del IICA (fascículos metodológicos). Leer: [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md); [IICA2017-SIGET4](wiki/documentos/IICA2017-SIGET4.md); [IICA2017-SIGET5](wiki/documentos/IICA2017-SIGET5.md)
- **[DTPN (FAO)](wiki/conceptos/dtpn.md)** (`concepto_dtpn`) — Desarrollo Territorial Participativo y Negociado: enfoque FAO basado en diálogo y pactos territoriales. Leer: [FAO2005-DTPN](wiki/documentos/FAO2005-DTPN.md); [FAO2013-DTPN](wiki/documentos/FAO2013-DTPN.md); [IICA2017-SIGET5](wiki/documentos/IICA2017-SIGET5.md)

## Rutas de lectura

**1. Fundamentos del DTR (empieza aquí)** — Lo esencial del enfoque territorial: de la definición IICA al balance regional.

[Desarrollo rural sostenible: enfoque territorial (sinopsis)](wiki/documentos/IICA2003-SINOP.md) (2003) → [El enfoque territorial del desarrollo rural](wiki/documentos/IICA2003-ET.md) (2003) → [Desarrollo territorial rural](wiki/documentos/RIMISP2004-DTR.md) (2004) → [Enfoques de desarrollo territorial y rural](wiki/documentos/CIDES2009-ENF.md) (2009) → [Políticas para la prosperidad rural](wiki/documentos/IICA2006-PROSP.md) (2006) → [Desarrollo territorial rural en América Latina y el Caribe](wiki/documentos/FAO2019-DTR.md) (2019)

**2. DTR aplicado a México** — LDRS, consejos, Estrategia de Desarrollo Territorial y Red GTD.

[Construyendo el desarrollo rural sustentable en los territorios de México](wiki/documentos/IICA2005-MX.md) (2005) → [Catastro de políticas y programas de desarrollo territorial rural en México](wiki/documentos/RIMISP2009-CAT.md) (2009) → [Seguimiento a la Estrategia de Desarrollo Territorial](wiki/documentos/IICA2011-EDT.md) (2011) → [Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla](wiki/documentos/GYPP2015-EDTR.md) (2015) → [Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México](wiki/documentos/IICA2013-CASOS.md) (2013) → [Las redes de conocimiento para la gestión territorial: el caso de la Red GTD](wiki/documentos/GYPP2018-REDGTD.md) (2018) → [Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec](wiki/documentos/OAX2008-PMDRS.md) (2008)

**3. Gestión territorial paso a paso (métodos)** — Del diagnóstico al plan y la facilitación: SiGET, métodos IICA y DTPN-FAO.

[SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales](wiki/documentos/IICA2016-SIGET1.md) (2016) → [SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales](wiki/documentos/IICA2017-SIGET4.md) (2017) → [SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales](wiki/documentos/IICA2017-SIGET5.md) (2017) → [Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación](wiki/documentos/IICA2008-SEPUL.md) (2008) → [Desarrollo territorial participativo y negociado (DTPN)](wiki/documentos/FAO2005-DTPN.md) (2005) → [DTPN: la facilitación para la gobernanza territorial](wiki/documentos/FAO2013-DTPN.md) (2013) → [Diagnóstico rural participativo y planificación comunitaria](wiki/documentos/FAO2008-DRP.md) (2008) → [Guía metodológica de sistematización](wiki/documentos/FAO2004-SIST.md) (2004)

**4. Extensionismo: de la transferencia a la gestión territorial** — Conceptos, diagnóstico OCDE, modelos y extensionismo territorial en México.

[Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria](wiki/documentos/IICA2010-EXTSAN.md) (2010) → [Análisis del extensionismo agrícola en México](wiki/documentos/OCDE2011-EXT.md) (2011) → [Extensionismo y gestión territorial para el desarrollo rural](wiki/documentos/IICA2012-EXTGT.md) (2012) → [Extensionismo territorial en un entorno de innovación y buenas prácticas](wiki/documentos/IICA2017-EXTTER.md) (2017) → [Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores](wiki/documentos/RIMISP2018-MOD.md) (2018) → [Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar](wiki/documentos/IICA2017-DVE.md) (2017) → [Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar](wiki/documentos/IICA2018-OFDEM.md) (2018)

**5. Operación y evaluación del extensionismo en México** — CECS, UTE/UTEP y evaluaciones estatales del componente de extensionismo.

[¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento](wiki/documentos/SAGARPA-CECS.md) (s/f) → [Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos](wiki/documentos/SAGARPA2012-UTE.md) (2012) → [Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)](wiki/documentos/SAGARPA2012-UTEP.md) (2012) → [Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013](wiki/documentos/SAGARPA2014-EVAL.md) (2014) → [Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas](wiki/documentos/SAGARPA2017-CHIS.md) (2017) → [Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México](wiki/documentos/SAGARPA2017-MEX.md) (2017) → [Informe de avance del Programa Institucional 2020 del INCA Rural](wiki/documentos/INCA2021-PI.md) (2021)

**6. PESA y seguridad alimentaria** — Metodología PESA, ADR, promoción comunitaria y evaluación.

[Metodología PESA México: manual para agentes de desarrollo rural](wiki/documentos/FAO2015-PESAMET.md) (2015) → [Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo](wiki/documentos/FAO2014-DIP1.md) (2014) → [Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad](wiki/documentos/FAO2014-DIP4.md) (2014) → [Experiencias del PESA en México](wiki/documentos/FAO2014-PESAEXP.md) (2014) → [Gobernanza y agencias de desarrollo rural en el PESA](wiki/documentos/AGER2020-ADR.md) (2020) → [Diseño de evaluación del PESA](wiki/documentos/CONEVAL2015-PESA.md) (2015) → [Evaluación integral del desempeño del PESA 2015 en Tlaxcala](wiki/documentos/TLAX2016-PESA.md) (2016) → [El PESA ante el recorte presupuestal 2017](wiki/documentos/EA2017-PESA.md) (2017) → [Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)](wiki/documentos/FAO2012-ELCSA.md) (2012)

**7. Escuelas de campo y metodologías de extensión** — ECA y extensión participativa en distintos sistemas productivos.

[Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria](wiki/documentos/FAO2009-ECA.md) (2009) → [Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)](wiki/documentos/FAO2011-ECA.md) (2011) → [Guía metodológica para ECA en sistemas silvopastoriles agroecológicos](wiki/documentos/FAO2015-ECASILVO.md) (2015) → [Guía para el establecimiento de escuelas de campo con enfoque de SAN](wiki/documentos/FAO2022-ECASAN.md) (2022) → [Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café](wiki/documentos/IICA2013-CAFE.md) (2013)

**8. Política vigente y futuro (2020-2026)** — Producción para el Bienestar, programa sectorial y extensión digital.

[Evaluación de procesos del programa Producción para el Bienestar](wiki/documentos/CONEVAL2022-PPB.md) (2022) → [Reglas de operación del programa Producción para el Bienestar 2026](wiki/documentos/SADER2026-ROP.md) (2026) → [Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance](wiki/documentos/SADER2026-PS.md) (2026) → [Asistencia técnica y extensión rural 4.0](wiki/documentos/IICA2021-ATER40.md) (2021) → [Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado](wiki/documentos/IICA2026-DIGITAL.md) (2026)

## Comunidades temáticas detectadas

1. **Extensionismo rural · Perfil del extensionista / agente de desarrollo · Asistencia técnica** — 20 documentos
2. **Enfoque territorial · Territorio rural · Actores territoriales y alianzas** — 15 documentos
3. **Nutrición y alimentación · Gobierno municipal · Escuelas de campo (ECA)** — 16 documentos
4. **PESA · Pobreza rural · Seguridad alimentaria y nutricional** — 14 documentos
5. **Política pública rural · Ciclo de gestión territorial · Estrategia de Desarrollo Territorial (EDT/EDTR)** — 6 documentos

## Catálogo de documentos

| Clave | Año | Título | Institución | Tipo | Ámbito |
|---|---|---|---|---|---|
| [IICA-RAR](wiki/documentos/IICA-RAR.md) | s/f | Experiencias de los extensionistas de la Red de Alto Rendimiento en el desarrollo rural en México | IICA | Estudio de caso | México |
| [SAGARPA-CECS](wiki/documentos/SAGARPA-CECS.md) | s/f | ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento | SAGARPA | Ficha técnica | México |
| [IICA2010-EXTSAN](wiki/documentos/IICA2010-EXTSAN.md) | 2010 | Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria | IICA | Marco conceptual | ALC |
| [OCDE2011-EXT](wiki/documentos/OCDE2011-EXT.md) | 2011 | Análisis del extensionismo agrícola en México | OCDE; SAGARPA; IICA | Evaluación | México |
| [IICA2012-EXTGT](wiki/documentos/IICA2012-EXTGT.md) | 2012 | Extensionismo y gestión territorial para el desarrollo rural | IICA; INCA Rural; Red GTD | Marco conceptual | México |
| [IICA2013-CAFE](wiki/documentos/IICA2013-CAFE.md) | 2013 | Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café | IICA | Metodología / manual | Centroamérica |
| [FAO2016-ATERP](wiki/documentos/FAO2016-ATERP.md) | 2016 | Asistencia técnica y extensión rural participativa en ALC | FAO | Marco conceptual | ALC |
| [FAO2016-SUR](wiki/documentos/FAO2016-SUR.md) | 2016 | Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur | FAO; BID | Estudio comparado | América del Sur |
| [IICA2017-DVE](wiki/documentos/IICA2017-DVE.md) | 2017 | Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar | IICA | Metodología / manual | ALC |
| [IICA2017-EXTTER](wiki/documentos/IICA2017-EXTTER.md) | 2017 | Extensionismo territorial en un entorno de innovación y buenas prácticas | IICA | Memoria de foro | México |
| [IICA2018-OFDEM](wiki/documentos/IICA2018-OFDEM.md) | 2018 | Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar | IICA | Marco conceptual | ALC |
| [RIMISP2018-MOD](wiki/documentos/RIMISP2018-MOD.md) | 2018 | Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores | RIMISP | Metodología / manual | México |
| [IICA2021-ATER40](wiki/documentos/IICA2021-ATER40.md) | 2021 | Asistencia técnica y extensión rural 4.0 | IICA | Ficha técnica | ALC |
| [INCA2021-PI](wiki/documentos/INCA2021-PI.md) | 2021 | Informe de avance del Programa Institucional 2020 del INCA Rural | INCA Rural | Informe institucional | México |
| [CH2022-FOREST](wiki/documentos/CH2022-FOREST.md) | 2022 | El papel de la extensión en procesos de gestión forestal sostenible en México | Chapingo (CIESTAAM) | Artículo académico | México |
| [IICA2026-DIGITAL](wiki/documentos/IICA2026-DIGITAL.md) | 2026 | Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado | IICA | Diagnóstico | MERCOSUR |
| [IICA2003-SINOP](wiki/documentos/IICA2003-SINOP.md) | 2003 | Desarrollo rural sostenible: enfoque territorial (sinopsis) | IICA | Ficha técnica | ALC |
| [IICA2003-ET](wiki/documentos/IICA2003-ET.md) | 2003 | El enfoque territorial del desarrollo rural | IICA | Marco conceptual | ALC |
| [RIMISP2004-DTR](wiki/documentos/RIMISP2004-DTR.md) | 2004 | Desarrollo territorial rural | RIMISP; FIDA; BID | Marco conceptual | ALC |
| [IICA2005-MX](wiki/documentos/IICA2005-MX.md) | 2005 | Construyendo el desarrollo rural sustentable en los territorios de México | IICA | Marco conceptual | México |
| [IICA2006-PROSP](wiki/documentos/IICA2006-PROSP.md) | 2006 | Políticas para la prosperidad rural | IICA | Marco conceptual | ALC |
| [FAO2007-DTR](wiki/documentos/FAO2007-DTR.md) | 2007 | Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México | FAO; BID | Estudio comparado | Brasil; Chile; México |
| [IICA2008-SEPUL](wiki/documentos/IICA2008-SEPUL.md) | 2008 | Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación | IICA | Metodología / manual | ALC |
| [CIDES2009-ENF](wiki/documentos/CIDES2009-ENF.md) | 2009 | Enfoques de desarrollo territorial y rural | CIDES-UMSA; RIMISP; IICA | Marco conceptual | Bolivia |
| [RIMISP2009-CAT](wiki/documentos/RIMISP2009-CAT.md) | 2009 | Catastro de políticas y programas de desarrollo territorial rural en México | RIMISP | Inventario de políticas | México |
| [IICA2011-EDT](wiki/documentos/IICA2011-EDT.md) | 2011 | Seguimiento a la Estrategia de Desarrollo Territorial | IICA; INCA Rural; Red GTD | Evaluación | México |
| [CAN2012-MOD](wiki/documentos/CAN2012-MOD.md) | 2012 | Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina | Comunidad Andina | Estudio de caso | Andes |
| [IICA2013-CASOS](wiki/documentos/IICA2013-CASOS.md) | 2013 | Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México | IICA; Red GTD | Estudio de caso | México |
| [FAO2015-IR](wiki/documentos/FAO2015-IR.md) | 2015 | Iniciativa regional agricultura familiar y desarrollo rural territorial | FAO | Ficha técnica | ALC |
| [GYPP2015-EDTR](wiki/documentos/GYPP2015-EDTR.md) | 2015 | Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla | Gestión y Política Pública (CIDE) | Artículo académico | Brasil; México |
| [FAO2016-COM](wiki/documentos/FAO2016-COM.md) | 2016 | Desarrollo territorial, innovación y comunicación rural | FAO | Memoria de foro | ALC |
| [GYPP2018-REDGTD](wiki/documentos/GYPP2018-REDGTD.md) | 2018 | Las redes de conocimiento para la gestión territorial: el caso de la Red GTD | Gestión y Política Pública (CIDE) | Artículo académico | México |
| [FAO2019-DTR](wiki/documentos/FAO2019-DTR.md) | 2019 | Desarrollo territorial rural en América Latina y el Caribe | FAO | Marco conceptual | ALC |
| [AGER2020-ADR](wiki/documentos/AGER2020-ADR.md) | 2020 | Gobernanza y agencias de desarrollo rural en el PESA | Revista Ager | Artículo académico | México |
| [FAO2020-CALDONO](wiki/documentos/FAO2020-CALDONO.md) | 2020 | Desarrollo territorial con la gente: la experiencia de Caldono | FAO | Estudio de caso | Colombia |
| [FAO2005-DTPN](wiki/documentos/FAO2005-DTPN.md) | 2005 | Desarrollo territorial participativo y negociado (DTPN) | FAO | Metodología / manual | Global |
| [FAO2009-ECA](wiki/documentos/FAO2009-ECA.md) | 2009 | Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria | FAO (PESA Nicaragua) | Metodología / manual | Nicaragua |
| [FAO2011-ECA](wiki/documentos/FAO2011-ECA.md) | 2011 | Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar) | FAO | Metodología / manual | El Salvador |
| [SAGARPA2012-UTEP](wiki/documentos/SAGARPA2012-UTEP.md) | 2012 | Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP) | SAGARPA; INIFAP | Normativa / lineamientos | México |
| [SAGARPA2012-UTE](wiki/documentos/SAGARPA2012-UTE.md) | 2012 | Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos | SAGARPA; INCA Rural | Normativa / lineamientos | México |
| [FAO2013-DTPN](wiki/documentos/FAO2013-DTPN.md) | 2013 | DTPN: la facilitación para la gobernanza territorial | FAO | Metodología / manual | Global |
| [FAO2013-ETP](wiki/documentos/FAO2013-ETP.md) | 2013 | Enfoque territorial participativo | FAO | Metodología / manual | Paraguay |
| [FAO2015-PESAMET](wiki/documentos/FAO2015-PESAMET.md) | 2015 | Metodología PESA México: manual para agentes de desarrollo rural | FAO; SAGARPA | Metodología / manual | México |
| [FAO2015-ECASILVO](wiki/documentos/FAO2015-ECASILVO.md) | 2015 | Guía metodológica para ECA en sistemas silvopastoriles agroecológicos | FAO | Metodología / manual | Colombia |
| [IICA2016-SIGET1](wiki/documentos/IICA2016-SIGET1.md) | 2016 | SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales | IICA | Metodología / manual | ALC |
| [IICA2017-SIGET4](wiki/documentos/IICA2017-SIGET4.md) | 2017 | SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales | IICA | Metodología / manual | ALC |
| [IICA2017-SIGET5](wiki/documentos/IICA2017-SIGET5.md) | 2017 | SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales | IICA | Metodología / manual | ALC |
| [FAO2022-ECASAN](wiki/documentos/FAO2022-ECASAN.md) | 2022 | Guía para el establecimiento de escuelas de campo con enfoque de SAN | FAO | Metodología / manual | El Salvador |
| [FAO2013-POB](wiki/documentos/FAO2013-POB.md) | 2013 | Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II) | FAO | Estudio comparado | ALC |
| [SAGARPA2014-EVAL](wiki/documentos/SAGARPA2014-EVAL.md) | 2014 | Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013 | SAGARPA; FAO | Evaluación | México (Veracruz) |
| [SAGARPA2017-CHIS](wiki/documentos/SAGARPA2017-CHIS.md) | 2017 | Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas | SAGARPA; FAO | Evaluación | México (Chiapas) |
| [SAGARPA2017-MEX](wiki/documentos/SAGARPA2017-MEX.md) | 2017 | Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México | SAGARPA; FAO | Evaluación | México (Edomex) |
| [CONEVAL2022-PPB](wiki/documentos/CONEVAL2022-PPB.md) | 2022 | Evaluación de procesos del programa Producción para el Bienestar | CONEVAL; Chapingo | Evaluación | México |
| [SADER2026-PS](wiki/documentos/SADER2026-PS.md) | 2026 | Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance | SADER | Política / normativa | México |
| [SADER2026-ROP](wiki/documentos/SADER2026-ROP.md) | 2026 | Reglas de operación del programa Producción para el Bienestar 2026 | SADER | Política / normativa | México |
| [FAO2004-SIST](wiki/documentos/FAO2004-SIST.md) | 2004 | Guía metodológica de sistematización | FAO (PESA Centroamérica) | Metodología / manual | Centroamérica |
| [FAO2008-DRP](wiki/documentos/FAO2008-DRP.md) | 2008 | Diagnóstico rural participativo y planificación comunitaria | FAO (PESA Nicaragua); INSFOP | Metodología / manual | Nicaragua |
| [OAX2008-PMDRS](wiki/documentos/OAX2008-PMDRS.md) | 2008 | Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec | Municipio de San Francisco Ozolotepec | Plan territorial | México (Oaxaca) |
| [FAO2012-ELCSA](wiki/documentos/FAO2012-ELCSA.md) | 2012 | Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA) | FAO | Metodología / manual | ALC |
| [FAO2012-SANMUN](wiki/documentos/FAO2012-SANMUN.md) | 2012 | Modelo de intervención en SAN a nivel municipal (San Juan de Limay) | FAO (PESA Nicaragua) | Estudio de caso | Nicaragua |
| [FAO2012-HUANACO](wiki/documentos/FAO2012-HUANACO.md) | 2012 | Plan de gestión comunitario y territorial Huañaco Millao | FAO | Plan territorial | Chile |
| [FAO2013-PANSAN](wiki/documentos/FAO2013-PANSAN.md) | 2013 | Panorama de la seguridad alimentaria y nutricional en México 2012 | FAO; SAGARPA | Diagnóstico | México |
| [FAO2014-DIP1](wiki/documentos/FAO2014-DIP1.md) | 2014 | Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-DIP2](wiki/documentos/FAO2014-DIP2.md) | 2014 | Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-DIP3](wiki/documentos/FAO2014-DIP3.md) | 2014 | Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-DIP4](wiki/documentos/FAO2014-DIP4.md) | 2014 | Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-DIP5](wiki/documentos/FAO2014-DIP5.md) | 2014 | Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-DIP6](wiki/documentos/FAO2014-DIP6.md) | 2014 | Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo | FAO; SAGARPA | Material de capacitación | México |
| [FAO2014-PESAEXP](wiki/documentos/FAO2014-PESAEXP.md) | 2014 | Experiencias del PESA en México | FAO; SAGARPA | Estudio de caso | México |
| [CONEVAL2015-PESA](wiki/documentos/CONEVAL2015-PESA.md) | 2015 | Diseño de evaluación del PESA | CONEVAL | Evaluación | México |
| [TLAX2016-PESA](wiki/documentos/TLAX2016-PESA.md) | 2016 | Evaluación integral del desempeño del PESA 2015 en Tlaxcala | El Colegio de Tlaxcala; Gobierno de Tlaxcala | Evaluación | México (Tlaxcala) |
| [EA2017-PESA](wiki/documentos/EA2017-PESA.md) | 2017 | El PESA ante el recorte presupuestal 2017 | Economía Actual (UAEMex) | Artículo académico | México |
| [FAO2017-PESA15](wiki/documentos/FAO2017-PESA15.md) | 2017 | 15 años del PESA en México | FAO; SAGARPA | Ficha técnica | México |
| [FAO2022-MUNSAN](wiki/documentos/FAO2022-MUNSAN.md) | 2022 | Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador | FAO | Estudio de caso | El Salvador |
