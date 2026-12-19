# -*- coding: utf-8 -*-
"""Mapa DTR: espejo del grafo de conocimiento BDTR como código Python.

ARCHIVO GENERADO por DTR_grafo/build.py: no lo edites a mano.

Cada nodo del grafo es una función y cada relación es una llamada, de modo que
las herramientas de grafos de código (Graphify) pueden navegar la biblioteca:
  - graphify_callers(concepto_X)   -> documentos y conceptos que apuntan a X
  - graphify_node(doc_Y)            -> ficha del documento y sus conceptos
  - graphify_impact(concepto_X)     -> todo lo que depende de X
Llamar una función devuelve un dict con la ficha del nodo y sus vecinos directos.
"""

def _nodo(tipo, id, etiqueta, descripcion, vecinos=(), **extra):
    """Ficha estándar de un nodo del grafo DTR."""
    return dict(tipo=tipo, id=id, etiqueta=etiqueta, descripcion=descripcion, vecinos=list(vecinos), **extra)

def eje_fundamentos(profundidad=0):
    """Eje DTR: Fundamentos del enfoque territorial. Qué es el territorio rural y por qué gestionarlo de forma integral: multidimensionalidad, multisectorialidad, cohesión territorial y articulación rural-urbana (IICA 2003)."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_enfoque_territorial(profundidad + 1), concepto_territorio(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1)]
    return _nodo("eje", "eje:fundamentos", "Fundamentos del enfoque territorial", "Qué es el territorio rural y por qué gestionarlo de forma integral: multidimensionalidad, multisectorialidad, cohesión territorial y articulación rural-urbana (IICA 2003).", vecinos)

def eje_politico_institucional(profundidad=0):
    """Eje DTR: Dimensión político-institucional. Gobernanza, institucionalidad, participación y concertación entre actores públicos, privados y sociales del territorio."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_gobernanza(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_participacion(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_actores_territoriales(profundidad + 1)]
    return _nodo("eje", "eje:politico_institucional", "Dimensión político-institucional", "Gobernanza, institucionalidad, participación y concertación entre actores públicos, privados y sociales del territorio.", vecinos)

def eje_economica(profundidad=0):
    """Eje DTR: Dimensión económica. Economía territorial: agricultura familiar, cadenas de valor, mercados, empleo rural no agrícola y transformación productiva."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_agricultura_familiar(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_mercados(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_financiamiento(profundidad + 1), concepto_cafe(profundidad + 1), concepto_ganaderia(profundidad + 1)]
    return _nodo("eje", "eje:economica", "Dimensión económica", "Economía territorial: agricultura familiar, cadenas de valor, mercados, empleo rural no agrícola y transformación productiva.", vecinos)

def eje_social(profundidad=0):
    """Eje DTR: Dimensión social y de bienestar. Pobreza, seguridad alimentaria y nutricional, inclusión de mujeres, jóvenes y pueblos indígenas."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_seguridad_alimentaria(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_elcsa(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_genero(profundidad + 1), concepto_juventud(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1)]
    return _nodo("eje", "eje:social", "Dimensión social y de bienestar", "Pobreza, seguridad alimentaria y nutricional, inclusión de mujeres, jóvenes y pueblos indígenas.", vecinos)

def eje_ambiental(profundidad=0):
    """Eje DTR: Dimensión ambiental. Gestión sostenible de recursos naturales, agua, suelo, bosques y adaptación al cambio climático."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_recursos_naturales(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_forestal(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_agroecologia(profundidad + 1)]
    return _nodo("eje", "eje:ambiental", "Dimensión ambiental", "Gestión sostenible de recursos naturales, agua, suelo, bosques y adaptación al cambio climático.", vecinos)

def eje_capacidades(profundidad=0):
    """Eje DTR: Extensionismo y desarrollo de capacidades. Servicios de asistencia técnica y extensión rural, innovación y gestión del conocimiento."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_extensionismo(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_productor_a_productor(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_cecs(profundidad + 1), concepto_extensionistas(profundidad + 1)]
    return _nodo("eje", "eje:capacidades", "Extensionismo y desarrollo de capacidades", "Servicios de asistencia técnica y extensión rural, innovación y gestión del conocimiento.", vecinos)

def eje_gestion(profundidad=0):
    """Eje DTR: Ciclo de gestión territorial y métodos. Diagnóstico, planeación, facilitación, ejecución, seguimiento, evaluación y sistematización."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_ciclo_gestion(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_focalizacion(profundidad + 1)]
    return _nodo("eje", "eje:gestion", "Ciclo de gestión territorial y métodos", "Diagnóstico, planeación, facilitación, ejecución, seguimiento, evaluación y sistematización.", vecinos)

def eje_politicas(profundidad=0):
    """Eje DTR: Políticas, programas e instituciones. Marco legal, programas públicos y organismos que impulsan el DTR."""
    vecinos = []
    if profundidad < 1:
        vecinos = [concepto_ldrs(profundidad + 1), concepto_pec(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_produccion_bienestar(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_ute(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_siget(profundidad + 1), concepto_dtpn(profundidad + 1)]
    return _nodo("eje", "eje:politicas", "Políticas, programas e instituciones", "Marco legal, programas públicos y organismos que impulsan el DTR.", vecinos)

def concepto_enfoque_territorial(profundidad=0):
    """Concepto DTR: Enfoque territorial.

    Visión del desarrollo rural que toma el territorio (y no el sector agrícola) como unidad de gestión, integrando dimensiones económica, social, ambiental y político-institucional.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - FAO2013-ETP: Enfoque territorial participativo
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_territorio(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_ciclo_gestion(profundidad + 1)]
    return _nodo("concepto", "c:enfoque_territorial", "Enfoque territorial", "Visión del desarrollo rural que toma el territorio (y no el sector agrícola) como unidad de gestión, integrando dimensiones económica, social, ambiental y político-institucional.", vecinos,
                 documentos=["FAO2019-DTR", "CAN2012-MOD", "FAO2015-IR", "IICA2016-SIGET1", "FAO2013-ETP", "RIMISP2004-DTR", "FAO2016-COM", "IICA2003-ET", "FAO2007-DTR", "IICA2017-SIGET4", "GYPP2018-REDGTD", "GYPP2015-EDTR", "IICA2017-SIGET5", "IICA2003-SINOP", "FAO2020-CALDONO", "AGER2020-ADR", "CIDES2009-ENF", "IICA2008-SEPUL", "IICA2012-EXTGT", "IICA2011-EDT", "FAO2005-DTPN", "FAO2022-MUNSAN", "IICA2017-EXTTER", "FAO2013-DTPN", "IICA2005-MX", "IICA2006-PROSP"])

def concepto_territorio(profundidad=0):
    """Concepto DTR: Territorio rural.

    Espacio con identidad, construido socialmente, donde interactúan actores, instituciones, recursos y actividades económicas; unidad de planeación del DTR.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1)]
    return _nodo("concepto", "c:territorio", "Territorio rural", "Espacio con identidad, construido socialmente, donde interactúan actores, instituciones, recursos y actividades económicas; unidad de planeación del DTR.", vecinos,
                 documentos=["FAO2015-IR", "IICA2016-SIGET1", "IICA2008-SEPUL", "IICA2017-SIGET5", "FAO2019-DTR", "IICA2017-SIGET4", "IICA2006-PROSP", "IICA2003-ET", "GYPP2015-EDTR", "IICA2005-MX", "AGER2020-ADR", "CIDES2009-ENF", "IICA2003-SINOP", "GYPP2018-REDGTD", "CAN2012-MOD", "IICA2012-EXTGT", "RIMISP2004-DTR", "FAO2007-DTR"])

def concepto_multidimensionalidad(profundidad=0):
    """Concepto DTR: Multidimensionalidad.

    Principio IICA: el desarrollo territorial se analiza y gestiona a la vez en sus dimensiones económica, sociocultural, ambiental y político-institucional, con políticas multisectoriales.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1)]
    return _nodo("concepto", "c:multidimensionalidad", "Multidimensionalidad", "Principio IICA: el desarrollo territorial se analiza y gestiona a la vez en sus dimensiones económica, sociocultural, ambiental y político-institucional, con políticas multisectoriales.", vecinos,
                 documentos=["IICA2003-SINOP", "IICA2003-ET", "IICA2008-SEPUL", "CIDES2009-ENF", "FAO2012-SANMUN", "FAO2019-DTR", "RIMISP2004-DTR", "FAO2013-PANSAN", "GYPP2018-REDGTD"])

def concepto_cohesion_territorial(profundidad=0):
    """Concepto DTR: Cohesión social y territorial.

    Objetivo de reducir brechas entre territorios y grupos sociales, para que todos accedan a oportunidades y servicios.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1), concepto_genero(profundidad + 1), concepto_juventud(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1)]
    return _nodo("concepto", "c:cohesion_territorial", "Cohesión social y territorial", "Objetivo de reducir brechas entre territorios y grupos sociales, para que todos accedan a oportunidades y servicios.", vecinos,
                 documentos=["IICA2003-SINOP", "FAO2020-CALDONO", "IICA2003-ET", "CAN2012-MOD", "FAO2019-DTR", "IICA2008-SEPUL", "SAGARPA2017-CHIS", "FAO2016-COM", "CIDES2009-ENF", "SADER2026-PS", "IICA2016-SIGET1"])

def concepto_rural_urbano(profundidad=0):
    """Concepto DTR: Vínculos rural-urbanos y nueva ruralidad.

    Reconoce la interdependencia entre campo y ciudades pequeñas e intermedias, y la diversificación de las economías rurales.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - RIMISP2004-DTR: Desarrollo territorial rural
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - IICA2006-PROSP: Políticas para la prosperidad rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1)]
    return _nodo("concepto", "c:rural_urbano", "Vínculos rural-urbanos y nueva ruralidad", "Reconoce la interdependencia entre campo y ciudades pequeñas e intermedias, y la diversificación de las economías rurales.", vecinos,
                 documentos=["FAO2019-DTR", "RIMISP2004-DTR", "IICA2003-ET", "FAO2013-POB", "CIDES2009-ENF", "IICA2006-PROSP"])

def concepto_identidad_territorial(profundidad=0):
    """Concepto DTR: Identidad territorial.

    Rasgos culturales, históricos y productivos que cohesionan un territorio y pueden valorizarse económicamente.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - RIMISP2004-DTR: Desarrollo territorial rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1)]
    return _nodo("concepto", "c:identidad_territorial", "Identidad territorial", "Rasgos culturales, históricos y productivos que cohesionan un territorio y pueden valorizarse económicamente.", vecinos,
                 documentos=["CAN2012-MOD", "CIDES2009-ENF", "IICA2008-SEPUL", "IICA2016-SIGET1", "RIMISP2004-DTR"])

def concepto_capitales_territoriales(profundidad=0):
    """Concepto DTR: Capitales del territorio.

    Dotación de capital humano, social, natural, físico y financiero sobre la que se construyen las estrategias de desarrollo y los medios de vida.

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1)]
    return _nodo("concepto", "c:capitales_territoriales", "Capitales del territorio", "Dotación de capital humano, social, natural, físico y financiero sobre la que se construyen las estrategias de desarrollo y los medios de vida.", vecinos,
                 documentos=["IICA2003-ET", "IICA2003-SINOP", "AGER2020-ADR", "FAO2013-DTPN", "IICA2008-SEPUL", "IICA2006-PROSP", "FAO2013-POB"])

def concepto_desarrollo_sostenible(profundidad=0):
    """Concepto DTR: Desarrollo rural sostenible.

    Desarrollo que equilibra crecimiento, equidad y conservación; en México se institucionaliza como desarrollo rural sustentable (LDRS).

    Eje: Fundamentos del enfoque territorial.
    Documentos principales:
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_fundamentos(profundidad + 1), concepto_recursos_naturales(profundidad + 1)]
    return _nodo("concepto", "c:desarrollo_sostenible", "Desarrollo rural sostenible", "Desarrollo que equilibra crecimiento, equidad y conservación; en México se institucionaliza como desarrollo rural sustentable (LDRS).", vecinos,
                 documentos=["IICA2008-SEPUL", "IICA2003-SINOP", "OAX2008-PMDRS", "IICA2003-ET", "FAO2015-IR", "IICA2005-MX", "SADER2026-PS", "FAO2020-CALDONO", "CH2022-FOREST", "INCA2021-PI", "FAO2014-PESAEXP", "SADER2026-ROP", "FAO2022-MUNSAN", "IICA2017-DVE", "SAGARPA2012-UTE", "FAO2004-SIST", "FAO2012-HUANACO", "FAO2015-ECASILVO"])

def concepto_gobernanza(profundidad=0):
    """Concepto DTR: Gobernanza territorial.

    Reglas, espacios y prácticas mediante los cuales los actores de un territorio deciden, coordinan y rinden cuentas sobre su desarrollo.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - RIMISP2004-DTR: Desarrollo territorial rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_participacion(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_actores_territoriales(profundidad + 1)]
    return _nodo("concepto", "c:gobernanza", "Gobernanza territorial", "Reglas, espacios y prácticas mediante los cuales los actores de un territorio deciden, coordinan y rinden cuentas sobre su desarrollo.", vecinos,
                 documentos=["AGER2020-ADR", "FAO2013-DTPN", "IICA2017-SIGET5", "IICA2016-SIGET1", "IICA2017-SIGET4", "FAO2016-COM", "FAO2019-DTR", "FAO2013-PANSAN", "FAO2005-DTPN", "IICA2008-SEPUL", "RIMISP2004-DTR"])

def concepto_institucionalidad(profundidad=0):
    """Concepto DTR: Institucionalidad y transformación institucional.

    Conjunto de organizaciones y reglas; en Schejtman-Berdegué, la transformación institucional acompaña a la productiva para que el crecimiento sea incluyente.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - RIMISP2004-DTR: Desarrollo territorial rural
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_gobernanza(profundidad + 1)]
    return _nodo("concepto", "c:institucionalidad", "Institucionalidad y transformación institucional", "Conjunto de organizaciones y reglas; en Schejtman-Berdegué, la transformación institucional acompaña a la productiva para que el crecimiento sea incluyente.", vecinos,
                 documentos=["IICA2003-SINOP", "IICA2003-ET", "IICA2016-SIGET1", "IICA2017-SIGET5", "GYPP2018-REDGTD", "CIDES2009-ENF", "IICA2006-PROSP", "FAO2019-DTR", "RIMISP2004-DTR", "GYPP2015-EDTR", "IICA2005-MX", "IICA2017-DVE", "FAO2007-DTR", "FAO2016-SUR", "IICA2017-SIGET4", "CAN2012-MOD", "IICA2010-EXTSAN", "FAO2012-HUANACO"])

def concepto_participacion(profundidad=0):
    """Concepto DTR: Participación social.

    Involucramiento efectivo de la población y sus organizaciones en el diagnóstico, la decisión y el control de las acciones de desarrollo.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - FAO2013-ETP: Enfoque territorial participativo
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - FAO2014-DIP3: Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - FAO2014-DIP5: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1)]
    return _nodo("concepto", "c:participacion", "Participación social", "Involucramiento efectivo de la población y sus organizaciones en el diagnóstico, la decisión y el control de las acciones de desarrollo.", vecinos,
                 documentos=["FAO2013-ETP", "GYPP2015-EDTR", "FAO2014-DIP3", "FAO2008-DRP", "FAO2014-DIP5", "FAO2015-PESAMET", "CAN2012-MOD", "FAO2005-DTPN", "IICA2017-SIGET4", "IICA2013-CAFE", "FAO2013-DTPN", "CH2022-FOREST", "FAO2009-ECA", "FAO2014-DIP2", "FAO2022-ECASAN", "FAO2004-SIST", "FAO2014-DIP6", "FAO2012-HUANACO", "SADER2026-ROP", "FAO2015-ECASILVO"])

def concepto_concertacion(profundidad=0):
    """Concepto DTR: Concertación y negociación.

    Construcción de acuerdos entre actores con intereses distintos; núcleo del enfoque DTPN de la FAO.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - RIMISP2004-DTR: Desarrollo territorial rural
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1)]
    return _nodo("concepto", "c:concertacion", "Concertación y negociación", "Construcción de acuerdos entre actores con intereses distintos; núcleo del enfoque DTPN de la FAO.", vecinos,
                 documentos=["FAO2013-DTPN", "FAO2005-DTPN", "IICA2017-SIGET4", "IICA2017-SIGET5", "CAN2012-MOD", "IICA2016-SIGET1", "RIMISP2004-DTR", "RIMISP2018-MOD", "FAO2019-DTR", "IICA2006-PROSP", "FAO2007-DTR", "SAGARPA2012-UTE"])

def concepto_consejos_drs(profundidad=0):
    """Concepto DTR: Consejos de desarrollo rural sustentable.

    Instancias de participación creadas por la LDRS (municipal, distrital, estatal, nacional) para planear y concertar el desarrollo rural.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_plan_territorial(profundidad + 1)]
    return _nodo("concepto", "c:consejos_drs", "Consejos de desarrollo rural sustentable", "Instancias de participación creadas por la LDRS (municipal, distrital, estatal, nacional) para planear y concertar el desarrollo rural.", vecinos,
                 documentos=["GYPP2015-EDTR", "IICA2005-MX", "IICA2011-EDT", "OAX2008-PMDRS", "IICA2012-EXTGT", "FAO2007-DTR", "IICA2013-CASOS"])

def concepto_capital_social(profundidad=0):
    """Concepto DTR: Capital social.

    Redes, normas y confianza que facilitan la acción colectiva en el territorio.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_gobernanza(profundidad + 1)]
    return _nodo("concepto", "c:capital_social", "Capital social", "Redes, normas y confianza que facilitan la acción colectiva en el territorio.", vecinos,
                 documentos=["GYPP2018-REDGTD", "IICA2003-ET", "FAO2005-DTPN", "CIDES2009-ENF", "IICA2026-DIGITAL", "IICA2006-PROSP", "FAO2014-DIP1", "FAO2013-DTPN", "IICA2008-SEPUL", "FAO2019-DTR"])

def concepto_descentralizacion(profundidad=0):
    """Concepto DTR: Descentralización y federalismo.

    Transferencia de funciones y recursos a gobiernos subnacionales y locales.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - RIMISP2004-DTR: Desarrollo territorial rural
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_municipio(profundidad + 1)]
    return _nodo("concepto", "c:descentralizacion", "Descentralización y federalismo", "Transferencia de funciones y recursos a gobiernos subnacionales y locales.", vecinos,
                 documentos=["RIMISP2004-DTR", "IICA2010-EXTSAN", "GYPP2015-EDTR", "FAO2016-SUR", "IICA2003-SINOP", "IICA2017-SIGET5", "FAO2013-DTPN", "IICA2005-MX", "IICA2003-ET", "OCDE2011-EXT", "FAO2005-DTPN", "CIDES2009-ENF", "FAO2019-DTR", "CAN2012-MOD", "FAO2007-DTR", "FAO2013-POB"])

def concepto_municipio(profundidad=0):
    """Concepto DTR: Gobierno municipal.

    Nivel de gobierno más cercano al territorio; actor clave de la planeación y de la gestión de la SAN.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_consejos_drs(profundidad + 1)]
    return _nodo("concepto", "c:municipio", "Gobierno municipal", "Nivel de gobierno más cercano al territorio; actor clave de la planeación y de la gestión de la SAN.", vecinos,
                 documentos=["FAO2022-MUNSAN", "OAX2008-PMDRS", "IICA2005-MX", "FAO2007-DTR", "FAO2020-CALDONO", "FAO2012-SANMUN", "IICA2011-EDT", "FAO2012-HUANACO", "GYPP2015-EDTR", "RIMISP2009-CAT", "FAO2014-PESAEXP", "AGER2020-ADR", "CAN2012-MOD", "IICA2013-CASOS", "CIDES2009-ENF", "FAO2013-PANSAN", "FAO2022-ECASAN", "CONEVAL2022-PPB", "FAO2009-ECA", "FAO2014-DIP6", "SADER2026-ROP", "FAO2008-DRP", "SAGARPA2017-MEX", "FAO2015-ECASILVO", "FAO2012-ELCSA"])

def concepto_organizacion_productores(profundidad=0):
    """Concepto DTR: Organización y asociatividad.

    Formas asociativas de productores y comunidades para producir, comercializar y gestionar.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - FAO2014-DIP6: Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1), concepto_mercados(profundidad + 1)]
    return _nodo("concepto", "c:organizacion_productores", "Organización y asociatividad", "Formas asociativas de productores y comunidades para producir, comercializar y gestionar.", vecinos,
                 documentos=["FAO2020-CALDONO", "RIMISP2018-MOD", "FAO2016-COM", "FAO2016-SUR", "IICA2013-CAFE", "IICA2026-DIGITAL", "RIMISP2004-DTR", "FAO2007-DTR", "FAO2005-DTPN", "IICA2017-DVE", "SAGARPA2017-MEX", "FAO2014-DIP6"])

def concepto_actores_territoriales(profundidad=0):
    """Concepto DTR: Actores territoriales y alianzas.

    Personas, organizaciones e instituciones con intereses en el territorio, y las alianzas entre ellas.

    Eje: Dimensión político-institucional.
    Documentos principales:
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politico_institucional(profundidad + 1)]
    return _nodo("concepto", "c:actores_territoriales", "Actores territoriales y alianzas", "Personas, organizaciones e instituciones con intereses en el territorio, y las alianzas entre ellas.", vecinos,
                 documentos=["IICA2017-SIGET4", "IICA2016-SIGET1", "FAO2019-DTR", "IICA2017-SIGET5", "IICA2003-ET", "CAN2012-MOD", "FAO2007-DTR", "IICA2003-SINOP", "IICA2008-SEPUL", "IICA2012-EXTGT", "FAO2013-DTPN", "FAO2005-DTPN", "GYPP2015-EDTR", "GYPP2018-REDGTD", "CIDES2009-ENF", "AGER2020-ADR", "IICA2005-MX", "FAO2012-SANMUN", "FAO2012-ELCSA"])

def concepto_agricultura_familiar(profundidad=0):
    """Concepto DTR: Agricultura familiar.

    Producción gestionada por la familia con mano de obra predominantemente familiar; sujeto central de las políticas DTR en ALC.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1)]
    return _nodo("concepto", "c:agricultura_familiar", "Agricultura familiar", "Producción gestionada por la familia con mano de obra predominantemente familiar; sujeto central de las políticas DTR en ALC.", vecinos,
                 documentos=["FAO2015-IR", "FAO2016-COM", "IICA2016-SIGET1", "FAO2022-MUNSAN", "IICA2017-DVE", "IICA2018-OFDEM", "IICA2026-DIGITAL", "FAO2011-ECA", "FAO2016-SUR", "FAO2022-ECASAN", "IICA2017-SIGET4", "IICA2010-EXTSAN", "GYPP2015-EDTR", "IICA2017-SIGET5", "FAO2013-POB", "FAO2007-DTR", "FAO2015-ECASILVO"])

def concepto_pequenos_productores(profundidad=0):
    """Concepto DTR: Pequeños productores.

    Unidades productivas de escala reducida, población objetivo de PESA, extensionismo y Producción para el Bienestar.

    Eje: Dimensión económica.
    Documentos principales:
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1)]
    return _nodo("concepto", "c:pequenos_productores", "Pequeños productores", "Unidades productivas de escala reducida, población objetivo de PESA, extensionismo y Producción para el Bienestar.", vecinos,
                 documentos=["SAGARPA2017-MEX", "FAO2015-PESAMET", "IICA2018-OFDEM", "SAGARPA2017-CHIS", "RIMISP2018-MOD", "IICA2017-EXTTER", "RIMISP2004-DTR", "FAO2016-SUR", "AGER2020-ADR", "IICA2010-EXTSAN", "IICA2013-CAFE", "FAO2013-POB", "OCDE2011-EXT"])

def concepto_cadenas_valor(profundidad=0):
    """Concepto DTR: Cadenas de valor y sistemas producto.

    Articulación de eslabones de producción, transformación y comercialización; en México, «sistemas producto».

    Eje: Dimensión económica.
    Documentos principales:
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1)]
    return _nodo("concepto", "c:cadenas_valor", "Cadenas de valor y sistemas producto", "Articulación de eslabones de producción, transformación y comercialización; en México, «sistemas producto».", vecinos,
                 documentos=["SAGARPA2012-UTE", "FAO2020-CALDONO", "FAO2015-IR", "SAGARPA2012-UTEP", "SAGARPA2017-CHIS", "SAGARPA2014-EVAL", "OCDE2011-EXT", "IICA2018-OFDEM", "IICA2026-DIGITAL", "CH2022-FOREST", "OAX2008-PMDRS", "IICA2017-EXTTER", "FAO2011-ECA", "IICA2003-SINOP", "SAGARPA2017-MEX", "IICA2010-EXTSAN"])

def concepto_mercados(profundidad=0):
    """Concepto DTR: Mercados y comercialización.

    Vinculación de productores con compradores y circuitos de comercialización.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2013-ETP: Enfoque territorial participativo
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1)]
    return _nodo("concepto", "c:mercados", "Mercados y comercialización", "Vinculación de productores con compradores y circuitos de comercialización.", vecinos,
                 documentos=["FAO2013-ETP", "SADER2026-PS", "IICA2026-DIGITAL", "FAO2012-SANMUN", "FAO2016-SUR", "FAO2020-CALDONO", "FAO2011-ECA", "FAO2014-PESAEXP", "SAGARPA2017-CHIS", "FAO2009-ECA", "FAO2014-DIP1", "FAO2012-HUANACO", "SADER2026-ROP"])

def concepto_transformacion_productiva(profundidad=0):
    """Concepto DTR: Transformación productiva.

    Articulación competitiva y sustentable de la economía del territorio con mercados dinámicos (Schejtman-Berdegué).

    Eje: Dimensión económica.
    Documentos principales:
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1), concepto_mercados(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_cadenas_valor(profundidad + 1)]
    return _nodo("concepto", "c:transformacion_productiva", "Transformación productiva", "Articulación competitiva y sustentable de la economía del territorio con mercados dinámicos (Schejtman-Berdegué).", vecinos,
                 documentos=["RIMISP2004-DTR", "FAO2011-ECA", "CIDES2009-ENF", "IICA2003-ET", "IICA2005-MX", "CAN2012-MOD", "IICA2006-PROSP", "OAX2008-PMDRS", "FAO2013-POB"])

def concepto_empleo_no_agricola(profundidad=0):
    """Concepto DTR: Empleo e ingreso rural no agrícola.

    Fuentes de ingreso rural fuera de la agricultura: servicios, turismo, agroindustria, comercio.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - RIMISP2004-DTR: Desarrollo territorial rural
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1)]
    return _nodo("concepto", "c:empleo_no_agricola", "Empleo e ingreso rural no agrícola", "Fuentes de ingreso rural fuera de la agricultura: servicios, turismo, agroindustria, comercio.", vecinos,
                 documentos=["FAO2019-DTR", "IICA2006-PROSP", "RIMISP2004-DTR", "FAO2013-POB"])

def concepto_proyectos_productivos(profundidad=0):
    """Concepto DTR: Proyectos productivos.

    Inversiones concretas en unidades productivas o grupos, usualmente financiadas por programas públicos.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2013-ETP: Enfoque territorial participativo
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1)]
    return _nodo("concepto", "c:proyectos_productivos", "Proyectos productivos", "Inversiones concretas en unidades productivas o grupos, usualmente financiadas por programas públicos.", vecinos,
                 documentos=["FAO2013-ETP", "FAO2020-CALDONO", "IICA2018-OFDEM", "CONEVAL2015-PESA", "AGER2020-ADR", "RIMISP2009-CAT", "FAO2014-PESAEXP", "OAX2008-PMDRS", "FAO2007-DTR", "FAO2012-HUANACO"])

def concepto_financiamiento(profundidad=0):
    """Concepto DTR: Financiamiento rural.

    Acceso a crédito, ahorro y servicios financieros en el medio rural.

    Eje: Dimensión económica.
    Documentos principales:
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1), concepto_proyectos_productivos(profundidad + 1)]
    return _nodo("concepto", "c:financiamiento", "Financiamiento rural", "Acceso a crédito, ahorro y servicios financieros en el medio rural.", vecinos,
                 documentos=["IICA2018-OFDEM", "FAO2016-COM", "IICA2006-PROSP", "FAO2013-POB"])

def concepto_cafe(profundidad=0):
    """Concepto DTR: Café.

    Cadena productiva emblemática de la agricultura familiar mesoamericana.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1), concepto_cadenas_valor(profundidad + 1)]
    return _nodo("concepto", "c:cafe", "Café", "Cadena productiva emblemática de la agricultura familiar mesoamericana.", vecinos,
                 documentos=["FAO2020-CALDONO", "IICA2013-CAFE", "OAX2008-PMDRS", "CONEVAL2022-PPB", "IICA2018-OFDEM", "FAO2014-PESAEXP", "SAGARPA2017-CHIS", "FAO2014-DIP4", "SADER2026-ROP", "SAGARPA2014-EVAL", "SADER2026-PS", "SAGARPA2017-MEX", "FAO2016-SUR", "FAO2013-PANSAN", "OCDE2011-EXT"])

def concepto_ganaderia(profundidad=0):
    """Concepto DTR: Ganadería y silvopastoril.

    Sistemas pecuarios y silvopastoriles; incluye el modelo GGAVATT de extensión pecuaria.

    Eje: Dimensión económica.
    Documentos principales:
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - FAO2013-ETP: Enfoque territorial participativo
      - FAO2014-PESAEXP: Experiencias del PESA en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_economica(profundidad + 1), concepto_agroecologia(profundidad + 1)]
    return _nodo("concepto", "c:ganaderia", "Ganadería y silvopastoril", "Sistemas pecuarios y silvopastoriles; incluye el modelo GGAVATT de extensión pecuaria.", vecinos,
                 documentos=["FAO2015-ECASILVO", "SAGARPA2012-UTEP", "SAGARPA2014-EVAL", "SAGARPA2017-CHIS", "TLAX2016-PESA", "SAGARPA2017-MEX", "FAO2008-DRP", "FAO2009-ECA", "SADER2026-PS", "CH2022-FOREST", "FAO2013-ETP", "FAO2014-PESAEXP", "CONEVAL2015-PESA", "FAO2012-HUANACO", "FAO2014-DIP5", "OCDE2011-EXT", "INCA2021-PI", "FAO2014-DIP4", "FAO2022-MUNSAN", "FAO2014-DIP6", "FAO2014-DIP1", "FAO2014-DIP2", "FAO2014-DIP3"])

def concepto_seguridad_alimentaria(profundidad=0):
    """Concepto DTR: Seguridad alimentaria y nutricional.

    Acceso físico y económico de todas las personas, en todo momento, a alimentos suficientes, inocuos y nutritivos (FAO); eje del PESA.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - FAO2013-ETP: Enfoque territorial participativo
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2012-ELCSA: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - EA2017-PESA: El PESA ante el recorte presupuestal 2017
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_elcsa(profundidad + 1), concepto_agricultura_familiar(profundidad + 1)]
    return _nodo("concepto", "c:seguridad_alimentaria", "Seguridad alimentaria y nutricional", "Acceso físico y económico de todas las personas, en todo momento, a alimentos suficientes, inocuos y nutritivos (FAO); eje del PESA.", vecinos,
                 documentos=["FAO2012-SANMUN", "OAX2008-PMDRS", "FAO2022-MUNSAN", "FAO2013-ETP", "FAO2014-DIP4", "FAO2012-ELCSA", "FAO2014-PESAEXP", "FAO2009-ECA", "FAO2013-PANSAN", "FAO2011-ECA", "EA2017-PESA", "TLAX2016-PESA", "SAGARPA-CECS", "FAO2014-DIP1", "FAO2015-PESAMET", "FAO2022-ECASAN", "FAO2014-DIP5", "IICA2010-EXTSAN", "CONEVAL2015-PESA", "FAO2014-DIP6", "FAO2004-SIST", "IICA2003-SINOP", "FAO2014-DIP2", "FAO2012-HUANACO", "SADER2026-ROP", "FAO2014-DIP3", "FAO2015-ECASILVO"])

def concepto_nutricion(profundidad=0):
    """Concepto DTR: Nutrición y alimentación.

    Dimensión del consumo y aprovechamiento biológico de los alimentos.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - FAO2013-ETP: Enfoque territorial participativo
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2012-ELCSA: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - FAO2014-DIP5: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:nutricion", "Nutrición y alimentación", "Dimensión del consumo y aprovechamiento biológico de los alimentos.", vecinos,
                 documentos=["FAO2022-MUNSAN", "FAO2012-SANMUN", "FAO2013-PANSAN", "FAO2013-ETP", "FAO2009-ECA", "FAO2022-ECASAN", "FAO2011-ECA", "FAO2014-PESAEXP", "FAO2014-DIP4", "FAO2012-ELCSA", "FAO2015-PESAMET", "FAO2014-DIP5", "FAO2016-COM", "FAO2015-ECASILVO", "TLAX2016-PESA", "FAO2014-DIP1", "SAGARPA2012-UTEP", "CONEVAL2015-PESA", "FAO2014-DIP2", "FAO2014-DIP6", "FAO2004-SIST", "FAO2013-DTPN"])

def concepto_pobreza(profundidad=0):
    """Concepto DTR: Pobreza rural.

    Carencias de ingreso y derechos en el medio rural; criterio de focalización de muchas políticas.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - EA2017-PESA: El PESA ante el recorte presupuestal 2017
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - RIMISP2004-DTR: Desarrollo territorial rural
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1)]
    return _nodo("concepto", "c:pobreza", "Pobreza rural", "Carencias de ingreso y derechos en el medio rural; criterio de focalización de muchas políticas.", vecinos,
                 documentos=["FAO2013-POB", "FAO2015-IR", "IICA2006-PROSP", "EA2017-PESA", "INCA2021-PI", "CONEVAL2015-PESA", "TLAX2016-PESA", "IICA2013-CASOS", "AGER2020-ADR", "RIMISP2004-DTR", "IICA2003-ET", "FAO2014-DIP1", "FAO2015-PESAMET", "CIDES2009-ENF", "RIMISP2009-CAT", "FAO2013-PANSAN", "FAO2012-SANMUN", "CAN2012-MOD", "IICA2003-SINOP", "FAO2012-ELCSA", "FAO2014-PESAEXP", "SAGARPA2017-CHIS", "FAO2022-MUNSAN", "OCDE2011-EXT", "IICA2010-EXTSAN", "FAO2014-DIP4", "FAO2014-DIP5"])

def concepto_elcsa(profundidad=0):
    """Concepto DTR: Escala ELCSA.

    Escala Latinoamericana y Caribeña de Seguridad Alimentaria: instrumento de medición de experiencias de hambre en hogares.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2012-ELCSA: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:elcsa", "Escala ELCSA", "Escala Latinoamericana y Caribeña de Seguridad Alimentaria: instrumento de medición de experiencias de hambre en hogares.", vecinos,
                 documentos=["FAO2012-ELCSA", "FAO2013-PANSAN"])

def concepto_traspatio(profundidad=0):
    """Concepto DTR: Traspatio y hogar saludable.

    Estrategia PESA de producción de alimentos y mejora de la vivienda a nivel del hogar.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2014-DIP5: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - FAO2014-DIP3: Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:traspatio", "Traspatio y hogar saludable", "Estrategia PESA de producción de alimentos y mejora de la vivienda a nivel del hogar.", vecinos,
                 documentos=["FAO2014-DIP5", "FAO2022-ECASAN", "FAO2014-PESAEXP", "FAO2015-PESAMET", "FAO2014-DIP4", "FAO2014-DIP1", "TLAX2016-PESA", "FAO2014-DIP3", "IICA2011-EDT", "SAGARPA2012-UTEP", "FAO2014-DIP2", "OAX2008-PMDRS", "RIMISP2009-CAT", "SADER2026-PS"])

def concepto_genero(profundidad=0):
    """Concepto DTR: Género y mujeres rurales.

    Inclusión y empoderamiento de las mujeres rurales en la producción, la organización y la toma de decisiones.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:genero", "Género y mujeres rurales", "Inclusión y empoderamiento de las mujeres rurales en la producción, la organización y la toma de decisiones.", vecinos,
                 documentos=["FAO2015-IR", "RIMISP2018-MOD", "IICA2006-PROSP", "SADER2026-PS", "FAO2008-DRP", "FAO2012-SANMUN", "SADER2026-ROP", "INCA2021-PI", "OAX2008-PMDRS", "FAO2014-PESAEXP", "FAO2013-POB", "FAO2022-ECASAN", "FAO2011-ECA", "FAO2014-DIP4", "FAO2014-DIP2", "FAO2013-PANSAN", "FAO2009-ECA", "FAO2014-DIP3", "FAO2004-SIST", "FAO2012-HUANACO", "FAO2012-ELCSA"])

def concepto_juventud(profundidad=0):
    """Concepto DTR: Juventud rural.

    Jóvenes rurales y relevo generacional en la agricultura y el territorio.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:juventud", "Juventud rural", "Jóvenes rurales y relevo generacional en la agricultura y el territorio.", vecinos,
                 documentos=["INCA2021-PI", "FAO2012-SANMUN", "FAO2014-DIP1", "FAO2014-DIP4", "FAO2013-POB", "CONEVAL2022-PPB", "FAO2014-DIP2", "FAO2015-ECASILVO"])

def concepto_pueblos_indigenas(profundidad=0):
    """Concepto DTR: Pueblos indígenas.

    Pueblos y comunidades indígenas, con derechos territoriales y formas propias de organización.

    Eje: Dimensión social y de bienestar.
    Documentos principales:
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - FAO2013-ETP: Enfoque territorial participativo
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_social(profundidad + 1)]
    return _nodo("concepto", "c:pueblos_indigenas", "Pueblos indígenas", "Pueblos y comunidades indígenas, con derechos territoriales y formas propias de organización.", vecinos,
                 documentos=["FAO2020-CALDONO", "IICA2005-MX", "FAO2013-ETP", "RIMISP2009-CAT", "FAO2012-HUANACO", "SADER2026-PS", "FAO2013-PANSAN", "FAO2013-POB", "SADER2026-ROP", "IICA2006-PROSP", "INCA2021-PI", "AGER2020-ADR", "CAN2012-MOD", "OAX2008-PMDRS", "FAO2005-DTPN", "IICA2010-EXTSAN", "CONEVAL2022-PPB", "FAO2014-DIP2", "FAO2012-ELCSA"])

def concepto_recursos_naturales(profundidad=0):
    """Concepto DTR: Gestión de recursos naturales.

    Uso y conservación de los recursos naturales como base del desarrollo territorial.

    Eje: Dimensión ambiental.
    Documentos principales:
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - FAO2019-DTR: Desarrollo territorial rural en América Latina y el Caribe
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_ambiental(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_forestal(profundidad + 1)]
    return _nodo("concepto", "c:recursos_naturales", "Gestión de recursos naturales", "Uso y conservación de los recursos naturales como base del desarrollo territorial.", vecinos,
                 documentos=["IICA2003-ET", "IICA2003-SINOP", "RIMISP2009-CAT", "IICA2008-SEPUL", "FAO2014-DIP1", "INCA2021-PI", "FAO2019-DTR", "IICA2006-PROSP", "FAO2005-DTPN", "FAO2013-PANSAN", "FAO2013-DTPN", "FAO2014-DIP4", "FAO2014-DIP2", "FAO2014-DIP5", "FAO2015-ECASILVO", "FAO2012-HUANACO"])

def concepto_agua_suelo(profundidad=0):
    """Concepto DTR: Agua y suelo.

    Obras y prácticas de conservación de suelo y agua (COUSSA en México).

    Eje: Dimensión ambiental.
    Documentos principales:
      - FAO2014-DIP5: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_ambiental(profundidad + 1)]
    return _nodo("concepto", "c:agua_suelo", "Agua y suelo", "Obras y prácticas de conservación de suelo y agua (COUSSA en México).", vecinos,
                 documentos=["FAO2014-DIP5", "TLAX2016-PESA", "FAO2014-DIP4", "FAO2014-DIP2", "SAGARPA2012-UTEP", "OAX2008-PMDRS"])

def concepto_forestal(profundidad=0):
    """Concepto DTR: Gestión forestal comunitaria.

    Manejo de bosques, a menudo comunitario o ejidal, y extensión silvícola.

    Eje: Dimensión ambiental.
    Documentos principales:
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_ambiental(profundidad + 1)]
    return _nodo("concepto", "c:forestal", "Gestión forestal comunitaria", "Manejo de bosques, a menudo comunitario o ejidal, y extensión silvícola.", vecinos,
                 documentos=["CH2022-FOREST", "FAO2012-HUANACO", "RIMISP2009-CAT", "FAO2008-DRP", "OAX2008-PMDRS", "SAGARPA2012-UTEP", "FAO2015-ECASILVO", "FAO2022-MUNSAN", "FAO2012-SANMUN", "FAO2011-ECA", "INCA2021-PI", "IICA2017-DVE", "FAO2005-DTPN", "FAO2013-DTPN", "FAO2014-DIP3", "FAO2014-DIP4"])

def concepto_cambio_climatico(profundidad=0):
    """Concepto DTR: Cambio climático y resiliencia.

    Adaptación, mitigación y gestión de riesgos climáticos en territorios rurales.

    Eje: Dimensión ambiental.
    Documentos principales:
      - FAO2015-IR: Iniciativa regional agricultura familiar y desarrollo rural territorial
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - IICA2006-PROSP: Políticas para la prosperidad rural
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_ambiental(profundidad + 1), concepto_recursos_naturales(profundidad + 1)]
    return _nodo("concepto", "c:cambio_climatico", "Cambio climático y resiliencia", "Adaptación, mitigación y gestión de riesgos climáticos en territorios rurales.", vecinos,
                 documentos=["FAO2015-IR", "SADER2026-PS", "FAO2022-MUNSAN", "FAO2013-PANSAN", "IICA2018-OFDEM", "IICA2012-EXTGT", "IICA2006-PROSP", "GYPP2018-REDGTD", "IICA2008-SEPUL", "IICA2017-EXTTER", "IICA2010-EXTSAN"])

def concepto_agroecologia(profundidad=0):
    """Concepto DTR: Agroecología.

    Producción basada en procesos ecológicos y saberes locales.

    Eje: Dimensión ambiental.
    Documentos principales:
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_ambiental(profundidad + 1), concepto_cambio_climatico(profundidad + 1)]
    return _nodo("concepto", "c:agroecologia", "Agroecología", "Producción basada en procesos ecológicos y saberes locales.", vecinos,
                 documentos=["FAO2011-ECA", "CONEVAL2022-PPB", "FAO2022-ECASAN", "SADER2026-PS", "FAO2015-ECASILVO", "FAO2020-CALDONO", "FAO2016-COM", "IICA2010-EXTSAN", "SADER2026-ROP", "FAO2012-SANMUN", "IICA2026-DIGITAL", "SAGARPA2012-UTEP"])

def concepto_extensionismo(profundidad=0):
    """Concepto DTR: Extensionismo rural.

    Servicio que acompaña a productores y comunidades para innovar, organizarse y mejorar sus medios de vida.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - IICA2021-ATER40: Asistencia técnica y extensión rural 4.0
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_productor_a_productor(profundidad + 1), concepto_extension_digital(profundidad + 1)]
    return _nodo("concepto", "c:extensionismo", "Extensionismo rural", "Servicio que acompaña a productores y comunidades para innovar, organizarse y mejorar sus medios de vida.", vecinos,
                 documentos=["SAGARPA2017-MEX", "SAGARPA2017-CHIS", "IICA2021-ATER40", "IICA2017-DVE", "IICA2017-EXTTER", "OCDE2011-EXT", "SAGARPA2014-EVAL", "RIMISP2018-MOD", "IICA2013-CAFE", "IICA2026-DIGITAL", "CH2022-FOREST", "IICA2010-EXTSAN", "FAO2016-SUR", "IICA2012-EXTGT", "FAO2022-MUNSAN", "FAO2016-COM", "IICA2018-OFDEM", "SAGARPA2012-UTE", "IICA2013-CASOS", "FAO2022-ECASAN", "GYPP2018-REDGTD", "INCA2021-PI", "IICA2011-EDT", "FAO2011-ECA", "FAO2009-ECA", "SAGARPA2012-UTEP"])

def concepto_asistencia_tecnica(profundidad=0):
    """Concepto DTR: Asistencia técnica.

    Servicio profesional orientado a resolver problemas técnico-productivos; en el modelo ATER se integra con la extensión.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - IICA2021-ATER40: Asistencia técnica y extensión rural 4.0
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:asistencia_tecnica", "Asistencia técnica", "Servicio profesional orientado a resolver problemas técnico-productivos; en el modelo ATER se integra con la extensión.", vecinos,
                 documentos=["IICA2021-ATER40", "IICA2017-DVE", "IICA2026-DIGITAL", "FAO2016-SUR", "OCDE2011-EXT", "RIMISP2018-MOD", "FAO2016-COM", "INCA2021-PI", "IICA2010-EXTSAN", "CONEVAL2022-PPB", "SADER2026-ROP", "SADER2026-PS", "SAGARPA2012-UTE", "SAGARPA2012-UTEP", "SAGARPA2014-EVAL", "FAO2022-MUNSAN", "IICA2018-OFDEM", "IICA2017-EXTTER", "TLAX2016-PESA", "CH2022-FOREST", "FAO2020-CALDONO"])

def concepto_desarrollo_capacidades(profundidad=0):
    """Concepto DTR: Desarrollo de capacidades.

    Procesos de aprendizaje que amplían las capacidades humanas, organizativas e institucionales.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - SAGARPA-CECS: ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:desarrollo_capacidades", "Desarrollo de capacidades", "Procesos de aprendizaje que amplían las capacidades humanas, organizativas e institucionales.", vecinos,
                 documentos=["SAGARPA2014-EVAL", "INCA2021-PI", "SAGARPA2012-UTE", "SAGARPA2017-CHIS", "SAGARPA-CECS", "SAGARPA2012-UTEP", "IICA2013-CAFE", "OCDE2011-EXT", "FAO2009-ECA", "OAX2008-PMDRS", "FAO2020-CALDONO", "SAGARPA2017-MEX", "FAO2014-PESAEXP", "IICA2017-DVE", "FAO2015-ECASILVO", "FAO2022-ECASAN", "FAO2012-HUANACO", "CH2022-FOREST", "FAO2014-DIP6", "CONEVAL2015-PESA", "FAO2014-DIP3", "FAO2014-DIP2", "FAO2014-DIP5", "FAO2012-ELCSA"])

def concepto_innovacion(profundidad=0):
    """Concepto DTR: Innovación.

    Introducción de cambios técnicos, organizativos o institucionales que generan valor en el territorio.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1)]
    return _nodo("concepto", "c:innovacion", "Innovación", "Introducción de cambios técnicos, organizativos o institucionales que generan valor en el territorio.", vecinos,
                 documentos=["FAO2016-COM", "IICA2017-EXTTER", "SAGARPA2014-EVAL", "IICA2013-CAFE", "CH2022-FOREST", "OCDE2011-EXT", "FAO2016-SUR", "IICA2018-OFDEM", "IICA2017-DVE", "IICA2026-DIGITAL", "RIMISP2018-MOD", "GYPP2018-REDGTD", "SAGARPA2017-CHIS", "SAGARPA2017-MEX", "FAO2019-DTR", "IICA2010-EXTSAN", "TLAX2016-PESA", "FAO2011-ECA", "FAO2022-ECASAN", "SAGARPA2012-UTE", "FAO2004-SIST"])

def concepto_transferencia_tecnologia(profundidad=0):
    """Concepto DTR: Transferencia de tecnología.

    Modelo lineal de difusión de tecnologías; criticado y complementado por enfoques de innovación y participación.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - IICA2010-EXTSAN: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:transferencia_tecnologia", "Transferencia de tecnología", "Modelo lineal de difusión de tecnologías; criticado y complementado por enfoques de innovación y participación.", vecinos,
                 documentos=["OCDE2011-EXT", "FAO2016-SUR", "CH2022-FOREST", "IICA2017-EXTTER", "INCA2021-PI", "FAO2009-ECA", "FAO2016-COM", "SADER2026-PS", "SAGARPA2012-UTEP", "IICA2010-EXTSAN", "RIMISP2018-MOD", "IICA2013-CAFE", "SAGARPA2014-EVAL"])

def concepto_escuelas_campo(profundidad=0):
    """Concepto DTR: Escuelas de campo (ECA).

    Método FAO de aprendizaje grupal por descubrimiento en la parcela, guiado por un facilitador.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
      - FAO2004-SIST: Guía metodológica de sistematización
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1), concepto_facilitacion(profundidad + 1)]
    return _nodo("concepto", "c:escuelas_campo", "Escuelas de campo (ECA)", "Método FAO de aprendizaje grupal por descubrimiento en la parcela, guiado por un facilitador.", vecinos,
                 documentos=["FAO2022-ECASAN", "FAO2009-ECA", "FAO2011-ECA", "FAO2015-ECASILVO", "CONEVAL2022-PPB", "IICA2013-CAFE", "FAO2020-CALDONO", "IICA2018-OFDEM", "SADER2026-PS", "FAO2004-SIST", "FAO2015-PESAMET"])

def concepto_productor_a_productor(profundidad=0):
    """Concepto DTR: De productor a productor.

    Extensión horizontal en la que productores experimentados enseñan a otros.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:productor_a_productor", "De productor a productor", "Extensión horizontal en la que productores experimentados enseñan a otros.", vecinos,
                 documentos=["IICA2013-CAFE", "IICA2018-OFDEM", "CONEVAL2022-PPB"])

def concepto_gestion_conocimiento(profundidad=0):
    """Concepto DTR: Gestión del conocimiento y redes.

    Generación, intercambio y uso del conocimiento entre actores; redes como la Red GTD.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:gestion_conocimiento", "Gestión del conocimiento y redes", "Generación, intercambio y uso del conocimiento entre actores; redes como la Red GTD.", vecinos,
                 documentos=["GYPP2018-REDGTD", "IICA2017-DVE", "INCA2021-PI", "IICA2003-SINOP", "IICA2016-SIGET1", "IICA2026-DIGITAL", "IICA2017-EXTTER"])

def concepto_extension_digital(profundidad=0):
    """Concepto DTR: Extensión digital y TIC.

    Uso de tecnologías digitales y móviles para prestar servicios de extensión.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:extension_digital", "Extensión digital y TIC", "Uso de tecnologías digitales y móviles para prestar servicios de extensión.", vecinos,
                 documentos=["IICA2026-DIGITAL", "IICA2017-DVE", "FAO2016-COM", "FAO2016-SUR", "IICA2018-OFDEM", "IICA2013-CAFE", "SADER2026-ROP", "OCDE2011-EXT"])

def concepto_cecs(profundidad=0):
    """Concepto DTR: CECS y centros de seguimiento.

    Centros Estatales de Capacitación y Seguimiento de la Calidad de los Servicios Profesionales (México).

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - SAGARPA-CECS: ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1), concepto_extensionistas(profundidad + 1)]
    return _nodo("concepto", "c:cecs", "CECS y centros de seguimiento", "Centros Estatales de Capacitación y Seguimiento de la Calidad de los Servicios Profesionales (México).", vecinos,
                 documentos=["SAGARPA-CECS", "SAGARPA2012-UTE", "IICA2013-CASOS", "IICA2012-EXTGT", "SAGARPA2012-UTEP", "SAGARPA2014-EVAL", "IICA2011-EDT", "RIMISP2009-CAT"])

def concepto_extensionistas(profundidad=0):
    """Concepto DTR: Perfil del extensionista / agente de desarrollo.

    Profesional que presta servicios de extensión y desarrollo; perfil, competencias y condiciones laborales.

    Eje: Extensionismo y desarrollo de capacidades.
    Documentos principales:
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - SAGARPA-CECS: ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - OCDE2011-EXT: Análisis del extensionismo agrícola en México
      - CH2022-FOREST: El papel de la extensión en procesos de gestión forestal sostenible en México
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_capacidades(profundidad + 1)]
    return _nodo("concepto", "c:extensionistas", "Perfil del extensionista / agente de desarrollo", "Profesional que presta servicios de extensión y desarrollo; perfil, competencias y condiciones laborales.", vecinos,
                 documentos=["SAGARPA2017-MEX", "SAGARPA2017-CHIS", "SAGARPA2012-UTE", "IICA2013-CAFE", "SAGARPA-CECS", "IICA2026-DIGITAL", "IICA2013-CASOS", "IICA2017-EXTTER", "RIMISP2018-MOD", "OCDE2011-EXT", "CH2022-FOREST", "SAGARPA2014-EVAL", "FAO2022-MUNSAN", "FAO2015-PESAMET", "IICA2012-EXTGT", "FAO2016-SUR", "SAGARPA2012-UTEP", "IICA2018-OFDEM", "IICA2010-EXTSAN", "IICA2011-EDT", "IICA2017-DVE", "FAO2013-DTPN", "FAO2011-ECA"])

def concepto_ciclo_gestion(profundidad=0):
    """Concepto DTR: Ciclo de gestión territorial.

    Secuencia diagnóstico–visión–plan–ejecución–seguimiento–aprendizaje con que los actores conducen el desarrollo de su territorio (SiGET).

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - FAO2013-ETP: Enfoque territorial participativo
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_sistematizacion(profundidad + 1)]
    return _nodo("concepto", "c:ciclo_gestion", "Ciclo de gestión territorial", "Secuencia diagnóstico–visión–plan–ejecución–seguimiento–aprendizaje con que los actores conducen el desarrollo de su territorio (SiGET).", vecinos,
                 documentos=["GYPP2018-REDGTD", "IICA2016-SIGET1", "FAO2013-ETP", "IICA2017-SIGET5", "IICA2017-SIGET4", "IICA2011-EDT", "IICA2012-EXTGT", "FAO2007-DTR", "CAN2012-MOD", "IICA2013-CASOS", "IICA2005-MX", "IICA2008-SEPUL", "IICA2017-EXTTER"])

def concepto_diagnostico_participativo(profundidad=0):
    """Concepto DTR: Diagnóstico participativo.

    Análisis colectivo de la situación del territorio o comunidad con herramientas participativas.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_planeacion_participativa(profundidad + 1)]
    return _nodo("concepto", "c:diagnostico_participativo", "Diagnóstico participativo", "Análisis colectivo de la situación del territorio o comunidad con herramientas participativas.", vecinos,
                 documentos=["FAO2008-DRP", "FAO2009-ECA", "GYPP2015-EDTR", "FAO2005-DTPN", "FAO2012-SANMUN", "IICA2012-EXTGT"])

def concepto_planeacion_participativa(profundidad=0):
    """Concepto DTR: Planeación participativa.

    Definición colectiva de visión, objetivos y acciones del desarrollo.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - CIDES2009-ENF: Enfoques de desarrollo territorial y rural
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_plan_territorial(profundidad + 1)]
    return _nodo("concepto", "c:planeacion_participativa", "Planeación participativa", "Definición colectiva de visión, objetivos y acciones del desarrollo.", vecinos,
                 documentos=["SAGARPA2012-UTE", "FAO2015-PESAMET", "RIMISP2009-CAT", "CIDES2009-ENF", "FAO2013-DTPN", "CONEVAL2022-PPB"])

def concepto_plan_territorial(profundidad=0):
    """Concepto DTR: Plan / agenda de desarrollo territorial.

    Instrumento que plasma la visión y la cartera de proyectos del territorio (p. ej., PMDRS).

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - FAO2012-HUANACO: Plan de gestión comunitario y territorial Huañaco Millao
      - OAX2008-PMDRS: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_proyectos_productivos(profundidad + 1)]
    return _nodo("concepto", "c:plan_territorial", "Plan / agenda de desarrollo territorial", "Instrumento que plasma la visión y la cartera de proyectos del territorio (p. ej., PMDRS).", vecinos,
                 documentos=["FAO2012-HUANACO", "OAX2008-PMDRS", "IICA2017-SIGET4", "GYPP2015-EDTR", "IICA2017-SIGET5", "FAO2007-DTR", "RIMISP2009-CAT", "FAO2005-DTPN"])

def concepto_facilitacion(profundidad=0):
    """Concepto DTR: Facilitación.

    Rol de acompañar procesos grupales de diálogo, aprendizaje y decisión sin imponer soluciones.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - FAO2015-ECASILVO: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos
      - FAO2011-ECA: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - FAO2008-DRP: Diagnóstico rural participativo y planificación comunitaria
      - IICA2018-OFDEM: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_participacion(profundidad + 1)]
    return _nodo("concepto", "c:facilitacion", "Facilitación", "Rol de acompañar procesos grupales de diálogo, aprendizaje y decisión sin imponer soluciones.", vecinos,
                 documentos=["FAO2009-ECA", "FAO2013-DTPN", "FAO2015-ECASILVO", "FAO2011-ECA", "FAO2015-PESAMET", "FAO2022-ECASAN", "IICA2013-CAFE", "IICA2017-SIGET4", "FAO2005-DTPN", "FAO2014-DIP2", "FAO2008-DRP", "IICA2018-OFDEM", "FAO2014-DIP3", "FAO2004-SIST"])

def concepto_promocion_comunitaria(profundidad=0):
    """Concepto DTR: Promoción comunitaria.

    Trabajo de animación y organización comunitaria realizado por promotores locales.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2014-DIP6: Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo
      - FAO2014-DIP5: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar
      - FAO2014-DIP3: Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - FAO2014-DIP4: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1)]
    return _nodo("concepto", "c:promocion_comunitaria", "Promoción comunitaria", "Trabajo de animación y organización comunitaria realizado por promotores locales.", vecinos,
                 documentos=["FAO2014-DIP1", "FAO2014-DIP6", "FAO2014-DIP5", "FAO2014-DIP3", "FAO2014-DIP2", "FAO2014-DIP4", "FAO2015-PESAMET", "RIMISP2009-CAT"])

def concepto_monitoreo_evaluacion(profundidad=0):
    """Concepto DTR: Seguimiento y evaluación.

    Medición de procesos, resultados e impactos para rendir cuentas y aprender.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - FAO2016-SUR: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur
      - FAO2022-ECASAN: Guía para el establecimiento de escuelas de campo con enfoque de SAN
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - FAO2012-ELCSA: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_indicadores(profundidad + 1)]
    return _nodo("concepto", "c:monitoreo_evaluacion", "Seguimiento y evaluación", "Medición de procesos, resultados e impactos para rendir cuentas y aprender.", vecinos,
                 documentos=["SAGARPA2014-EVAL", "CONEVAL2022-PPB", "CONEVAL2015-PESA", "IICA2026-DIGITAL", "TLAX2016-PESA", "FAO2016-SUR", "FAO2022-ECASAN", "SAGARPA2017-MEX", "FAO2012-SANMUN", "SAGARPA2017-CHIS", "IICA2017-DVE", "FAO2012-ELCSA", "IICA2013-CAFE", "FAO2014-DIP6", "FAO2004-SIST"])

def concepto_indicadores(profundidad=0):
    """Concepto DTR: Indicadores.

    Variables que miden avance; incluye índices como el de desarrollo sostenible del IICA (biograma).

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - FAO2012-ELCSA: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1)]
    return _nodo("concepto", "c:indicadores", "Indicadores", "Variables que miden avance; incluye índices como el de desarrollo sostenible del IICA (biograma).", vecinos,
                 documentos=["INCA2021-PI", "TLAX2016-PESA", "SAGARPA2012-UTEP", "FAO2012-ELCSA", "IICA2017-SIGET5", "SAGARPA2014-EVAL", "FAO2007-DTR", "SAGARPA2012-UTE", "CONEVAL2022-PPB", "SAGARPA2017-MEX", "IICA2005-MX", "IICA2008-SEPUL", "SADER2026-PS", "CONEVAL2015-PESA", "SAGARPA2017-CHIS", "FAO2012-HUANACO", "IICA2017-SIGET4", "FAO2013-PANSAN", "FAO2011-ECA", "FAO2013-POB", "FAO2004-SIST"])

def concepto_sistematizacion(profundidad=0):
    """Concepto DTR: Sistematización de experiencias.

    Reconstrucción crítica de experiencias para extraer aprendizajes y buenas prácticas.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - FAO2004-SIST: Guía metodológica de sistematización
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - IICA2013-CAFE: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - FAO2020-CALDONO: Desarrollo territorial con la gente: la experiencia de Caldono
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - CAN2012-MOD: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2026-DIGITAL: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - FAO2022-MUNSAN: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1)]
    return _nodo("concepto", "c:sistematizacion", "Sistematización de experiencias", "Reconstrucción crítica de experiencias para extraer aprendizajes y buenas prácticas.", vecinos,
                 documentos=["FAO2004-SIST", "FAO2012-SANMUN", "IICA2013-CAFE", "FAO2015-PESAMET", "IICA2017-EXTTER", "FAO2020-CALDONO", "FAO2016-COM", "CAN2012-MOD", "IICA2017-SIGET4", "IICA2026-DIGITAL", "FAO2014-PESAEXP", "FAO2022-MUNSAN", "IICA2016-SIGET1", "CONEVAL2022-PPB"])

def concepto_focalizacion(profundidad=0):
    """Concepto DTR: Focalización y selección de territorios.

    Criterios para decidir dónde y con quién intervenir.

    Eje: Ciclo de gestión territorial y métodos.
    Documentos principales:
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_gestion(profundidad + 1), concepto_pobreza(profundidad + 1)]
    return _nodo("concepto", "c:focalizacion", "Focalización y selección de territorios", "Criterios para decidir dónde y con quién intervenir.", vecinos,
                 documentos=["SAGARPA2017-MEX", "CONEVAL2022-PPB", "CONEVAL2015-PESA", "TLAX2016-PESA", "SADER2026-ROP", "IICA2017-DVE", "SAGARPA2014-EVAL", "RIMISP2009-CAT", "IICA2017-EXTTER", "SAGARPA2012-UTE", "AGER2020-ADR", "FAO2013-POB", "FAO2013-PANSAN", "FAO2015-PESAMET", "RIMISP2018-MOD"])

def concepto_ldrs(profundidad=0):
    """Concepto DTR: Ley de Desarrollo Rural Sustentable.

    Ley mexicana (2001) que crea los consejos de DRS, el PEC y la planeación territorial del desarrollo rural.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
      - INCA2021-PI: Informe de avance del Programa Institucional 2020 del INCA Rural
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_pec(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1)]
    return _nodo("concepto", "c:ldrs", "Ley de Desarrollo Rural Sustentable", "Ley mexicana (2001) que crea los consejos de DRS, el PEC y la planeación territorial del desarrollo rural.", vecinos,
                 documentos=["GYPP2015-EDTR", "IICA2005-MX", "INCA2021-PI", "SAGARPA2012-UTE", "GYPP2018-REDGTD", "IICA2013-CASOS", "IICA2012-EXTGT", "IICA2011-EDT", "RIMISP2018-MOD"])

def concepto_pec(profundidad=0):
    """Concepto DTR: Programa Especial Concurrente (PEC).

    Instrumento de la LDRS que concurre los presupuestos de todas las dependencias federales hacia el medio rural.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - IICA2005-MX: Construyendo el desarrollo rural sustentable en los territorios de México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_politica_publica(profundidad + 1)]
    return _nodo("concepto", "c:pec", "Programa Especial Concurrente (PEC)", "Instrumento de la LDRS que concurre los presupuestos de todas las dependencias federales hacia el medio rural.", vecinos,
                 documentos=["IICA2013-CASOS", "IICA2011-EDT", "GYPP2015-EDTR", "IICA2012-EXTGT", "TLAX2016-PESA", "IICA2005-MX"])

def concepto_pesa(profundidad=0):
    """Concepto DTR: PESA.

    Programa/Proyecto Estratégico de Seguridad Alimentaria (FAO-SAGARPA, 2002-2019): ADR, promoción comunitaria y proyectos en zonas marginadas.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - EA2017-PESA: El PESA ante el recorte presupuestal 2017
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - FAO2009-ECA: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2004-SIST: Guía metodológica de sistematización
      - FAO2012-SANMUN: Modelo de intervención en SAN a nivel municipal (San Juan de Limay)
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - FAO2014-DIP6: Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_adr(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_agua_suelo(profundidad + 1)]
    return _nodo("concepto", "c:pesa", "PESA", "Programa/Proyecto Estratégico de Seguridad Alimentaria (FAO-SAGARPA, 2002-2019): ADR, promoción comunitaria y proyectos en zonas marginadas.", vecinos,
                 documentos=["CONEVAL2015-PESA", "EA2017-PESA", "FAO2014-PESAEXP", "AGER2020-ADR", "TLAX2016-PESA", "FAO2015-PESAMET", "FAO2009-ECA", "FAO2014-DIP1", "FAO2004-SIST", "FAO2012-SANMUN", "FAO2014-DIP2", "FAO2014-DIP6", "FAO2014-DIP4", "IICA2011-EDT", "FAO2014-DIP3", "FAO2014-DIP5", "IICA2013-CASOS", "RIMISP2009-CAT"])

def concepto_adr(profundidad=0):
    """Concepto DTR: Agencias de Desarrollo Rural (ADR).

    Equipos técnicos que operan la metodología PESA en las microrregiones.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - FAO2014-PESAEXP: Experiencias del PESA en México
      - EA2017-PESA: El PESA ante el recorte presupuestal 2017
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - FAO2015-PESAMET: Metodología PESA México: manual para agentes de desarrollo rural
      - FAO2014-DIP1: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo
      - FAO2014-DIP2: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - FAO2014-DIP6: Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo
      - FAO2014-DIP3: Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_proyectos_productivos(profundidad + 1)]
    return _nodo("concepto", "c:adr", "Agencias de Desarrollo Rural (ADR)", "Equipos técnicos que operan la metodología PESA en las microrregiones.", vecinos,
                 documentos=["AGER2020-ADR", "CONEVAL2015-PESA", "FAO2014-PESAEXP", "EA2017-PESA", "TLAX2016-PESA", "FAO2015-PESAMET", "FAO2014-DIP1", "FAO2014-DIP2", "IICA2011-EDT", "IICA2013-CASOS", "FAO2014-DIP6", "FAO2014-DIP3", "RIMISP2009-CAT", "OCDE2011-EXT", "FAO2014-DIP5"])

def concepto_produccion_bienestar(profundidad=0):
    """Concepto DTR: Producción para el Bienestar.

    Programa federal (2019-) de apoyos directos a pequeños productores con acompañamiento técnico.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - SADER2026-PS: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1)]
    return _nodo("concepto", "c:produccion_bienestar", "Producción para el Bienestar", "Programa federal (2019-) de apoyos directos a pequeños productores con acompañamiento técnico.", vecinos,
                 documentos=["SADER2026-ROP", "CONEVAL2022-PPB", "SADER2026-PS"])

def concepto_estrategia_desarrollo_territorial(profundidad=0):
    """Concepto DTR: Estrategia de Desarrollo Territorial (EDT/EDTR).

    Estrategia mexicana de gestión territorial impulsada por SAGARPA-INCA Rural con apoyo IICA (2008-2012).

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - IICA2008-SEPUL: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - FAO2007-DTR: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_consejos_drs(profundidad + 1)]
    return _nodo("concepto", "c:estrategia_desarrollo_territorial", "Estrategia de Desarrollo Territorial (EDT/EDTR)", "Estrategia mexicana de gestión territorial impulsada por SAGARPA-INCA Rural con apoyo IICA (2008-2012).", vecinos,
                 documentos=["GYPP2015-EDTR", "IICA2011-EDT", "IICA2012-EXTGT", "IICA2017-SIGET4", "GYPP2018-REDGTD", "IICA2017-SIGET5", "IICA2008-SEPUL", "IICA2013-CASOS", "IICA2016-SIGET1", "FAO2007-DTR"])

def concepto_red_gtd(profundidad=0):
    """Concepto DTR: Red GTD.

    Red de Gestión Territorial para el Desarrollo Rural de México: red de conocimiento de técnicos y académicos.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1)]
    return _nodo("concepto", "c:red_gtd", "Red GTD", "Red de Gestión Territorial para el Desarrollo Rural de México: red de conocimiento de técnicos y académicos.", vecinos,
                 documentos=["GYPP2018-REDGTD", "IICA2012-EXTGT", "IICA2011-EDT", "RIMISP2018-MOD", "IICA2017-EXTTER", "IICA2013-CASOS"])

def concepto_componente_extensionismo(profundidad=0):
    """Concepto DTR: Componente de extensionismo (SAGARPA).

    Componente federal de capacidades y extensionismo rural (2011-2018) evaluado en varios estados.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_cecs(profundidad + 1), concepto_ute(profundidad + 1)]
    return _nodo("concepto", "c:componente_extensionismo", "Componente de extensionismo (SAGARPA)", "Componente federal de capacidades y extensionismo rural (2011-2018) evaluado en varios estados.", vecinos,
                 documentos=["SAGARPA2017-MEX", "SAGARPA2014-EVAL", "SAGARPA2017-CHIS", "SAGARPA2012-UTE", "RIMISP2018-MOD"])

def concepto_ute(profundidad=0):
    """Concepto DTR: UTE / UTEP.

    Unidades Técnicas Especializadas que dieron soporte metodológico al extensionismo por sistema producto.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - SAGARPA2012-UTEP: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)
      - SAGARPA-CECS: ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento
      - SAGARPA2012-UTE: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos
      - IICA2011-EDT: Seguimiento a la Estrategia de Desarrollo Territorial
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_cadenas_valor(profundidad + 1)]
    return _nodo("concepto", "c:ute", "UTE / UTEP", "Unidades Técnicas Especializadas que dieron soporte metodológico al extensionismo por sistema producto.", vecinos,
                 documentos=["SAGARPA2012-UTEP", "SAGARPA-CECS", "SAGARPA2012-UTE", "IICA2011-EDT", "IICA2013-CASOS"])

def concepto_reglas_operacion(profundidad=0):
    """Concepto DTR: Reglas de operación.

    Norma anual que define población objetivo, apoyos y procedimientos de un programa federal.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - SADER2026-ROP: Reglas de operación del programa Producción para el Bienestar 2026
      - CONEVAL2015-PESA: Diseño de evaluación del PESA
      - SAGARPA2017-CHIS: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas
      - CONEVAL2022-PPB: Evaluación de procesos del programa Producción para el Bienestar
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - SAGARPA2017-MEX: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México
      - IICA2013-CASOS: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México
      - RIMISP2009-CAT: Catastro de políticas y programas de desarrollo territorial rural en México
      - TLAX2016-PESA: Evaluación integral del desempeño del PESA 2015 en Tlaxcala
      - SAGARPA2014-EVAL: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013
      - RIMISP2018-MOD: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores
      - FAO2013-PANSAN: Panorama de la seguridad alimentaria y nutricional en México 2012
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1)]
    return _nodo("concepto", "c:reglas_operacion", "Reglas de operación", "Norma anual que define población objetivo, apoyos y procedimientos de un programa federal.", vecinos,
                 documentos=["SADER2026-ROP", "CONEVAL2015-PESA", "SAGARPA2017-CHIS", "CONEVAL2022-PPB", "AGER2020-ADR", "SAGARPA2017-MEX", "IICA2013-CASOS", "RIMISP2009-CAT", "TLAX2016-PESA", "SAGARPA2014-EVAL", "RIMISP2018-MOD", "FAO2013-PANSAN"])

def concepto_politica_publica(profundidad=0):
    """Concepto DTR: Política pública rural.

    Decisiones y programas públicos orientados al desarrollo rural.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - GYPP2018-REDGTD: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD
      - FAO2013-POB: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)
      - GYPP2015-EDTR: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla
      - IICA2003-SINOP: Desarrollo rural sostenible: enfoque territorial (sinopsis)
      - IICA2003-ET: El enfoque territorial del desarrollo rural
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
      - FAO2013-ETP: Enfoque territorial participativo
      - FAO2016-COM: Desarrollo territorial, innovación y comunicación rural
      - IICA2017-EXTTER: Extensionismo territorial en un entorno de innovación y buenas prácticas
      - AGER2020-ADR: Gobernanza y agencias de desarrollo rural en el PESA
      - IICA2017-DVE: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar
      - IICA2012-EXTGT: Extensionismo y gestión territorial para el desarrollo rural
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1)]
    return _nodo("concepto", "c:politica_publica", "Política pública rural", "Decisiones y programas públicos orientados al desarrollo rural.", vecinos,
                 documentos=["GYPP2018-REDGTD", "FAO2013-POB", "GYPP2015-EDTR", "IICA2003-SINOP", "IICA2003-ET", "IICA2017-SIGET5", "FAO2013-ETP", "FAO2016-COM", "IICA2017-EXTTER", "AGER2020-ADR", "IICA2017-DVE", "IICA2012-EXTGT", "IICA2016-SIGET1", "IICA2005-MX", "CIDES2009-ENF", "RIMISP2004-DTR", "FAO2016-SUR", "RIMISP2018-MOD", "IICA2026-DIGITAL", "SADER2026-ROP", "OCDE2011-EXT", "FAO2019-DTR", "FAO2012-ELCSA"])

def concepto_siget(profundidad=0):
    """Concepto DTR: SiGET (IICA).

    Sistema de Gestión Estratégica para el Desarrollo Territorial y la Agricultura Familiar del IICA (fascículos metodológicos).

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - IICA2016-SIGET1: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales
      - IICA2017-SIGET4: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_agricultura_familiar(profundidad + 1)]
    return _nodo("concepto", "c:siget", "SiGET (IICA)", "Sistema de Gestión Estratégica para el Desarrollo Territorial y la Agricultura Familiar del IICA (fascículos metodológicos).", vecinos,
                 documentos=["IICA2016-SIGET1", "IICA2017-SIGET4", "IICA2017-SIGET5"])

def concepto_dtpn(profundidad=0):
    """Concepto DTR: DTPN (FAO).

    Desarrollo Territorial Participativo y Negociado: enfoque FAO basado en diálogo y pactos territoriales.

    Eje: Políticas, programas e instituciones.
    Documentos principales:
      - FAO2005-DTPN: Desarrollo territorial participativo y negociado (DTPN)
      - FAO2013-DTPN: DTPN: la facilitación para la gobernanza territorial
      - IICA2017-SIGET5: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [eje_politicas(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_facilitacion(profundidad + 1)]
    return _nodo("concepto", "c:dtpn", "DTPN (FAO)", "Desarrollo Territorial Participativo y Negociado: enfoque FAO basado en diálogo y pactos territoriales.", vecinos,
                 documentos=["FAO2005-DTPN", "FAO2013-DTPN", "IICA2017-SIGET5"])

def doc_iica2021_ater40(profundidad=0):
    """Documento: Asistencia técnica y extensión rural 4.0 (IICA, 2021).

    Nota breve sobre cómo las plataformas digitales y móviles transforman la asistencia técnica y la extensión rural.

    Tipo: Ficha técnica. Escala: Regional (ALC).
    Texto: DTR_textos/01_Extensionismo/ASISTENCIA TÉCNICA Y EXTENSIÓN RURAL 4.0.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), doc_iica2026_digital(profundidad + 1), doc_iica2017_dve(profundidad + 1)]
    return _nodo("documento", "d:IICA2021-ATER40", "Asistencia técnica y extensión rural 4.0", "Nota breve sobre cómo las plataformas digitales y móviles transforman la asistencia técnica y la extensión rural.", vecinos,
                 institucion="IICA", anio="2021", texto="DTR_textos/01_Extensionismo/ASISTENCIA TÉCNICA Y EXTENSIÓN RURAL 4.0.txt")

def doc_iica2013_cafe(profundidad=0):
    """Documento: Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café (IICA, 2013).

    Guía de métodos de extensión (capacitación, organización y transferencia) aplicada a la cadena del café.

    Tipo: Metodología / manual. Escala: Regional (Centroamérica).
    Texto: DTR_textos/01_Extensionismo/Buenas prácticas de extensión para capacitar, organizar y transferir tecnologias a los productores de cafe.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_cafe(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_productor_a_productor(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_participacion(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1)]
    return _nodo("documento", "d:IICA2013-CAFE", "Buenas prácticas de extensión para capacitar, organizar y transferir tecnologías a los productores de café", "Guía de métodos de extensión (capacitación, organización y transferencia) aplicada a la cadena del café.", vecinos,
                 institucion="IICA", anio="2013", texto="DTR_textos/01_Extensionismo/Buenas prácticas de extensión para capacitar, organizar y transferir tecnologias a los productores de cafe.txt")

def doc_iica2017_dve(profundidad=0):
    """Documento: Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar (IICA, 2017).

    Herramienta IICA para autoevaluar el desempeño de los servicios de extensión y construir su visión y estrategia.

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/01_Extensionismo/Desempeño, Visión y Estrategia (DVE) para los servicios de Asistencia Técnica y Extensión .txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_forestal(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_iica2021_ater40(profundidad + 1), doc_iica2010_extsan(profundidad + 1), doc_ocde2011_ext(profundidad + 1)]
    return _nodo("documento", "d:IICA2017-DVE", "Desempeño, Visión y Estrategia (DVE) para los servicios de asistencia técnica y extensión rural con énfasis en agricultura familiar", "Herramienta IICA para autoevaluar el desempeño de los servicios de extensión y construir su visión y estrategia.", vecinos,
                 institucion="IICA", anio="2017", texto="DTR_textos/01_Extensionismo/Desempeño, Visión y Estrategia (DVE) para los servicios de Asistencia Técnica y Extensión .txt")

def doc_iica2018_ofdem(profundidad=0):
    """Documento: Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar (IICA, 2018).

    Tipología y casos latinoamericanos de mecanismos que articulan la oferta de servicios con la demanda de la agricultura familiar.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/01_Extensionismo/Estrategias y mecanismos que facilitan el acercamiento entre la oferta y demanda de servicios .txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_productor_a_productor(profundidad + 1), concepto_financiamiento(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_cafe(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_cadenas_valor(profundidad + 1)]
    return _nodo("documento", "d:IICA2018-OFDEM", "Estrategias y mecanismos que facilitan el acercamiento entre la oferta y la demanda de servicios de apoyo a la agricultura familiar", "Tipología y casos latinoamericanos de mecanismos que articulan la oferta de servicios con la demanda de la agricultura familiar.", vecinos,
                 institucion="IICA", anio="2018", texto="DTR_textos/01_Extensionismo/Estrategias y mecanismos que facilitan el acercamiento entre la oferta y demanda de servicios .txt")

def doc_iica_rar(profundidad=0):
    """Documento: Experiencias de los extensionistas de la Red de Alto Rendimiento en el desarrollo rural en México (IICA, s/f).

    PDF escaneado sin texto extraíble: requiere OCR. Sistematiza experiencias de extensionistas destacados en México.

    Tipo: Estudio de caso. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/Experiencias de los extensionistas de la red de alto rendimiento en el desarrollo rural en Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1)]
    return _nodo("documento", "d:IICA-RAR", "Experiencias de los extensionistas de la Red de Alto Rendimiento en el desarrollo rural en México", "PDF escaneado sin texto extraíble: requiere OCR. Sistematiza experiencias de extensionistas destacados en México.", vecinos,
                 institucion="IICA", anio="", texto="DTR_textos/01_Extensionismo/Experiencias de los extensionistas de la red de alto rendimiento en el desarrollo rural en Mexico.txt")

def doc_iica2017_extter(profundidad=0):
    """Documento: Extensionismo territorial en un entorno de innovación y buenas prácticas (IICA, 2017).

    Memoria del Foro Nacional de Extensionismo Integral, Desarrollo Humano y Gestión Territorial (2016).

    Tipo: Memoria de foro. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/Extensionismo territorial en un entorno de innovacion y buenas practicas.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), doc_ocde2011_ext(profundidad + 1), doc_rimisp2018_mod(profundidad + 1), doc_iica2012_extgt(profundidad + 1), doc_sagarpa2017_chis(profundidad + 1), doc_sagarpa2014_eval(profundidad + 1), doc_sagarpa2017_mex(profundidad + 1)]
    return _nodo("documento", "d:IICA2017-EXTTER", "Extensionismo territorial en un entorno de innovación y buenas prácticas", "Memoria del Foro Nacional de Extensionismo Integral, Desarrollo Humano y Gestión Territorial (2016).", vecinos,
                 institucion="IICA", anio="2017", texto="DTR_textos/01_Extensionismo/Extensionismo territorial en un entorno de innovacion y buenas practicas.txt")

def doc_iica2012_extgt(profundidad=0):
    """Documento: Extensionismo y gestión territorial para el desarrollo rural (IICA; INCA Rural; Red GTD, 2012).

    Propuesta de la Red GTD que vincula el extensionismo con la gestión territorial: «construyendo país desde el territorio».

    Tipo: Marco conceptual. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/Extensionismo y Gestión Territorial para el Desarrollo Rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), institucion_inca_rural(profundidad + 1), institucion_red_gtd(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_cecs(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_pec(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_territorio(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), doc_iica2017_extter(profundidad + 1), doc_iica2013_casos(profundidad + 1), doc_sagarpa2014_eval(profundidad + 1), doc_gypp2015_edtr(profundidad + 1), doc_ocde2011_ext(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_fao2005_dtpn(profundidad + 1), doc_iica2005_mx(profundidad + 1)]
    return _nodo("documento", "d:IICA2012-EXTGT", "Extensionismo y gestión territorial para el desarrollo rural", "Propuesta de la Red GTD que vincula el extensionismo con la gestión territorial: «construyendo país desde el territorio».", vecinos,
                 institucion="IICA; INCA Rural; Red GTD", anio="2012", texto="DTR_textos/01_Extensionismo/Extensionismo y Gestión Territorial para el Desarrollo Rural.txt")

def doc_fao2016_aterp(profundidad=0):
    """Documento: Asistencia técnica y extensión rural participativa en ALC (FAO, 2016).

    PDF casi sin texto extraíble (escaneado): requiere OCR. Enfoques participativos de extensión en la región.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/01_Extensionismo/FAO_2016_Asistencia_tecnica_y_extension_rural_participativa_ALC.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1)]
    return _nodo("documento", "d:FAO2016-ATERP", "Asistencia técnica y extensión rural participativa en ALC", "PDF casi sin texto extraíble (escaneado): requiere OCR. Enfoques participativos de extensión en la región.", vecinos,
                 institucion="FAO", anio="2016", texto="DTR_textos/01_Extensionismo/FAO_2016_Asistencia_tecnica_y_extension_rural_participativa_ALC.txt")

def doc_fao2016_sur(profundidad=0):
    """Documento: Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur (FAO; BID, 2016).

    Revisión comparada de reformas e inversión pública en los sistemas nacionales de extensión sudamericanos.

    Tipo: Estudio comparado. Escala: Regional (América del Sur).
    Texto: DTR_textos/01_Extensionismo/FAO_2016_Estrategias_reformas_e_inversiones_extension_rural_America_del_Sur.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_bid(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_mercados(profundidad + 1), concepto_cafe(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_politica_publica(profundidad + 1), doc_iica2010_extsan(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1)]
    return _nodo("documento", "d:FAO2016-SUR", "Estrategias, reformas e inversiones en los sistemas de extensión rural y asistencia técnica en América del Sur", "Revisión comparada de reformas e inversión pública en los sistemas nacionales de extensión sudamericanos.", vecinos,
                 institucion="FAO; BID", anio="2016", texto="DTR_textos/01_Extensionismo/FAO_2016_Estrategias_reformas_e_inversiones_extension_rural_America_del_Sur.txt")

def doc_ch2022_forest(profundidad=0):
    """Documento: El papel de la extensión en procesos de gestión forestal sostenible en México (Chapingo (CIESTAAM), 2022).

    Artículo sobre la extensión silvícola y su contribución a la gestión forestal comunitaria sostenible.

    Tipo: Artículo académico. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/FAO_2022_Papel_de_la_extension_en_gestion_forestal_sostenible_Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_chapingo_ciestaam(profundidad + 1), concepto_forestal(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_participacion(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1)]
    return _nodo("documento", "d:CH2022-FOREST", "El papel de la extensión en procesos de gestión forestal sostenible en México", "Artículo sobre la extensión silvícola y su contribución a la gestión forestal comunitaria sostenible.", vecinos,
                 institucion="Chapingo (CIESTAAM)", anio="2022", texto="DTR_textos/01_Extensionismo/FAO_2022_Papel_de_la_extension_en_gestion_forestal_sostenible_Mexico.txt")

def doc_iica2026_digital(profundidad=0):
    """Documento: Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado (IICA, 2026).

    Diagnóstico de brechas, necesidades y herramientas de extensión digital en los países del MERCOSUR ampliado.

    Tipo: Diagnóstico. Escala: Regional (MERCOSUR).
    Texto: DTR_textos/01_Extensionismo/IICA_2026_Extension_rural_digital_MERCOSUR.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_mercados(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_politica_publica(profundidad + 1), doc_iica2021_ater40(profundidad + 1)]
    return _nodo("documento", "d:IICA2026-DIGITAL", "Extensión rural digital: necesidades, desafíos y herramientas digitales en el MERCOSUR ampliado", "Diagnóstico de brechas, necesidades y herramientas de extensión digital en los países del MERCOSUR ampliado.", vecinos,
                 institucion="IICA", anio="2026", texto="DTR_textos/01_Extensionismo/IICA_2026_Extension_rural_digital_MERCOSUR.txt")

def doc_inca2021_pi(profundidad=0):
    """Documento: Informe de avance del Programa Institucional 2020 del INCA Rural (INCA Rural, 2021).

    Avances del INCA Rural en capacitación y extensión alineados al PND 2019-2024.

    Tipo: Informe institucional. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/INCA_Rural_2021_Informe_avance_Programa_Institucional_2020.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_inca_rural(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_juventud(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_genero(profundidad + 1), concepto_forestal(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_ganaderia(profundidad + 1)]
    return _nodo("documento", "d:INCA2021-PI", "Informe de avance del Programa Institucional 2020 del INCA Rural", "Avances del INCA Rural en capacitación y extensión alineados al PND 2019-2024.", vecinos,
                 institucion="INCA Rural", anio="2021", texto="DTR_textos/01_Extensionismo/INCA_Rural_2021_Informe_avance_Programa_Institucional_2020.txt")

def doc_ocde2011_ext(profundidad=0):
    """Documento: Análisis del extensionismo agrícola en México (OCDE; SAGARPA; IICA, 2011).

    Diagnóstico OCDE del sistema mexicano de extensión con recomendaciones de reforma; referencia clave para el extensionismo en México.

    Tipo: Evaluación. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/OCDE-SAGARPA_2011_Analisis_del_extensionismo_agricola_en_Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_ocde(profundidad + 1), institucion_sagarpa(profundidad + 1), institucion_iica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_adr(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_cafe(profundidad + 1), concepto_ganaderia(profundidad + 1), doc_iica2017_extter(profundidad + 1), doc_sagarpa2017_chis(profundidad + 1)]
    return _nodo("documento", "d:OCDE2011-EXT", "Análisis del extensionismo agrícola en México", "Diagnóstico OCDE del sistema mexicano de extensión con recomendaciones de reforma; referencia clave para el extensionismo en México.", vecinos,
                 institucion="OCDE; SAGARPA; IICA", anio="2011", texto="DTR_textos/01_Extensionismo/OCDE-SAGARPA_2011_Analisis_del_extensionismo_agricola_en_Mexico.txt")

def doc_rimisp2018_mod(profundidad=0):
    """Documento: Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores (RIMISP, 2018).

    Propuesta de modelo de extensionismo con asociatividad y desarrollo de capacidades para pequeños productores mexicanos.

    Tipo: Metodología / manual. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/RIMISP_2018_Modelo_intervencion_extensionismo_pequenos_productores.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_rimisp(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_genero(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_focalizacion(profundidad + 1), doc_iica2017_extter(profundidad + 1), doc_ocde2011_ext(profundidad + 1), doc_sagarpa2017_chis(profundidad + 1), doc_gypp2018_redgtd(profundidad + 1)]
    return _nodo("documento", "d:RIMISP2018-MOD", "Modelo de intervención de extensionismo, desarrollo de capacidades y asociatividad para pequeños productores", "Propuesta de modelo de extensionismo con asociatividad y desarrollo de capacidades para pequeños productores mexicanos.", vecinos,
                 institucion="RIMISP", anio="2018", texto="DTR_textos/01_Extensionismo/RIMISP_2018_Modelo_intervencion_extensionismo_pequenos_productores.txt")

def doc_sagarpa_cecs(profundidad=0):
    """Documento: ¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento (SAGARPA, s/f).

    Boletín sobre los CECS: instituciones acreditadas para capacitar y dar seguimiento a la calidad de los servicios profesionales.

    Tipo: Ficha técnica. Escala: Nacional (México).
    Texto: DTR_textos/01_Extensionismo/SAGARPA_Boletin_1_Que_son_los_CECS.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), concepto_cecs(profundidad + 1), concepto_ute(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), doc_sagarpa2012_ute(profundidad + 1), doc_sagarpa2012_utep(profundidad + 1), doc_iica2013_casos(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA-CECS", "¿Qué son los CECS? Centros Estatales de Capacitación y Seguimiento", "Boletín sobre los CECS: instituciones acreditadas para capacitar y dar seguimiento a la calidad de los servicios profesionales.", vecinos,
                 institucion="SAGARPA", anio="", texto="DTR_textos/01_Extensionismo/SAGARPA_Boletin_1_Que_son_los_CECS.txt")

def doc_iica2010_extsan(profundidad=0):
    """Documento: Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria (IICA, 2010).

    Aspectos conceptuales, situación y visión de futuro de la extensión rural en las Américas.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/01_Extensionismo/extensión rural  para el desarrollo de la agricultura y la seguridad alimentaria.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_pobreza(profundidad + 1), doc_iica2017_dve(profundidad + 1), doc_fao2016_sur(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:IICA2010-EXTSAN", "Extensión rural para el desarrollo de la agricultura y la seguridad alimentaria", "Aspectos conceptuales, situación y visión de futuro de la extensión rural en las Américas.", vecinos,
                 institucion="IICA", anio="2010", texto="DTR_textos/01_Extensionismo/extensión rural  para el desarrollo de la agricultura y la seguridad alimentaria.txt")

def doc_ager2020_adr(profundidad=0):
    """Documento: Gobernanza y agencias de desarrollo rural en el PESA (Revista Ager, 2020).

    Analiza la gobernanza del PESA en México y el papel de las Agencias de Desarrollo Rural (ADR).

    Tipo: Artículo académico. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/Ager_2020_Gobernanza_y_ADR_en_el_PESA.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_revista_ager(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_territorio(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_municipio(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_pequenos_productores(profundidad + 1), doc_coneval2015_pesa(profundidad + 1), doc_fao2015_pesamet(profundidad + 1)]
    return _nodo("documento", "d:AGER2020-ADR", "Gobernanza y agencias de desarrollo rural en el PESA", "Analiza la gobernanza del PESA en México y el papel de las Agencias de Desarrollo Rural (ADR).", vecinos,
                 institucion="Revista Ager", anio="2020", texto="DTR_textos/02_Gestion_territorial/Ager_2020_Gobernanza_y_ADR_en_el_PESA.txt")

def doc_iica2013_casos(profundidad=0):
    """Documento: Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México (IICA; Red GTD, 2013).

    Compendio de casos mexicanos de gestión territorial y desarrollo de capacidades; base empírica de la Red GTD.

    Tipo: Estudio de caso. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), institucion_red_gtd(profundidad + 1), concepto_cecs(profundidad + 1), concepto_pec(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_municipio(profundidad + 1), concepto_ute(profundidad + 1), doc_iica2012_extgt(profundidad + 1), doc_sagarpa_cecs(profundidad + 1), doc_sagarpa2012_ute(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:IICA2013-CASOS", "Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México", "Compendio de casos mexicanos de gestión territorial y desarrollo de capacidades; base empírica de la Red GTD.", vecinos,
                 institucion="IICA; Red GTD", anio="2013", texto="DTR_textos/02_Gestion_territorial/Análisis de casos de gestión territorial y de capacidades para el desarrollo rural en México.txt")

def doc_can2012_mod(profundidad=0):
    """Documento: Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina (Comunidad Andina, 2012).

    Experiencias y buenas prácticas del proyecto andino de desarrollo rural con enfoque territorial.

    Tipo: Estudio de caso. Escala: Regional (Andes).
    Texto: DTR_textos/02_Gestion_territorial/CAN_2012_Modelos_desarrollo_rural_enfoque_territorial.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_comunidad_andina(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_municipio(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_territorio(profundidad + 1), concepto_participacion(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_institucionalidad(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:CAN2012-MOD", "Modelos de desarrollo rural con enfoque territorial en los países de la Comunidad Andina", "Experiencias y buenas prácticas del proyecto andino de desarrollo rural con enfoque territorial.", vecinos,
                 institucion="Comunidad Andina", anio="2012", texto="DTR_textos/02_Gestion_territorial/CAN_2012_Modelos_desarrollo_rural_enfoque_territorial.txt")

def doc_cides2009_enf(profundidad=0):
    """Documento: Enfoques de desarrollo territorial y rural (CIDES-UMSA; RIMISP; IICA, 2009).

    Seminario que confronta enfoques de desarrollo territorial y rural desde la experiencia boliviana y andina.

    Tipo: Marco conceptual. Escala: Regional (Bolivia).
    Texto: DTR_textos/02_Gestion_territorial/CIDES-RIMISP_2009_Enfoques_de_desarrollo_territorial_y_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_cides_umsa(profundidad + 1), institucion_rimisp(profundidad + 1), institucion_iica(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_territorio(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:CIDES2009-ENF", "Enfoques de desarrollo territorial y rural", "Seminario que confronta enfoques de desarrollo territorial y rural desde la experiencia boliviana y andina.", vecinos,
                 institucion="CIDES-UMSA; RIMISP; IICA", anio="2009", texto="DTR_textos/02_Gestion_territorial/CIDES-RIMISP_2009_Enfoques_de_desarrollo_territorial_y_rural.txt")

def doc_fao2007_dtr(profundidad=0):
    """Documento: Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México (FAO; BID, 2007).

    Análisis comparado de políticas y experiencias de DTR en tres países.

    Tipo: Estudio comparado. Escala: Regional (Brasil; Chile; México).
    Texto: DTR_textos/02_Gestion_territorial/FAO_2007_Desarrollo_territorial_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_bid(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_municipio(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_territorio(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_descentralizacion(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:FAO2007-DTR", "Desarrollo territorial rural: análisis de experiencias en Brasil, Chile y México", "Análisis comparado de políticas y experiencias de DTR en tres países.", vecinos,
                 institucion="FAO; BID", anio="2007", texto="DTR_textos/02_Gestion_territorial/FAO_2007_Desarrollo_territorial_rural.txt")

def doc_fao2015_ir(profundidad=0):
    """Documento: Iniciativa regional agricultura familiar y desarrollo rural territorial (FAO, 2015).

    Ficha de la Iniciativa Regional 2 de FAO: agricultura familiar como eje del desarrollo rural territorial.

    Tipo: Ficha técnica. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/FAO_2015_Iniciativa_regional_agricultura_familiar_y_DRT.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_territorio(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_genero(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_iica2016_siget1(profundidad + 1), doc_fao2016_com(profundidad + 1)]
    return _nodo("documento", "d:FAO2015-IR", "Iniciativa regional agricultura familiar y desarrollo rural territorial", "Ficha de la Iniciativa Regional 2 de FAO: agricultura familiar como eje del desarrollo rural territorial.", vecinos,
                 institucion="FAO", anio="2015", texto="DTR_textos/02_Gestion_territorial/FAO_2015_Iniciativa_regional_agricultura_familiar_y_DRT.txt")

def doc_fao2016_com(profundidad=0):
    """Documento: Desarrollo territorial, innovación y comunicación rural (FAO, 2016).

    Resultados del foro regional de Brasilia (2015) sobre un enfoque integrado de territorio, innovación y comunicación rural.

    Tipo: Memoria de foro. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/FAO_2016_Desarrollo_territorial_innovacion_y_comunicacion_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_financiamiento(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), doc_fao2015_ir(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:FAO2016-COM", "Desarrollo territorial, innovación y comunicación rural", "Resultados del foro regional de Brasilia (2015) sobre un enfoque integrado de territorio, innovación y comunicación rural.", vecinos,
                 institucion="FAO", anio="2016", texto="DTR_textos/02_Gestion_territorial/FAO_2016_Desarrollo_territorial_innovacion_y_comunicacion_rural.txt")

def doc_fao2019_dtr(profundidad=0):
    """Documento: Desarrollo territorial rural en América Latina y el Caribe (FAO, 2019).

    Balance de 15 años de DTR en la región (serie 2030) y lecciones para una nueva generación de políticas.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/FAO_2019_Desarrollo_territorial_rural_en_ALC.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_territorio(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_politica_publica(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:FAO2019-DTR", "Desarrollo territorial rural en América Latina y el Caribe", "Balance de 15 años de DTR en la región (serie 2030) y lecciones para una nueva generación de políticas.", vecinos,
                 institucion="FAO", anio="2019", texto="DTR_textos/02_Gestion_territorial/FAO_2019_Desarrollo_territorial_rural_en_ALC.txt")

def doc_fao2020_caldono(profundidad=0):
    """Documento: Desarrollo territorial con la gente: la experiencia de Caldono (FAO, 2020).

    Caso de emprendimientos rurales y construcción de paz en Caldono, Cauca.

    Tipo: Estudio de caso. Escala: Local (Colombia).
    Texto: DTR_textos/02_Gestion_territorial/FAO_2020_Desarrollo_territorial_con_la_gente.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_cafe(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_municipio(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_mercados(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1)]
    return _nodo("documento", "d:FAO2020-CALDONO", "Desarrollo territorial con la gente: la experiencia de Caldono", "Caso de emprendimientos rurales y construcción de paz en Caldono, Cauca.", vecinos,
                 institucion="FAO", anio="2020", texto="DTR_textos/02_Gestion_territorial/FAO_2020_Desarrollo_territorial_con_la_gente.txt")

def doc_iica2008_sepul(profundidad=0):
    """Documento: Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación (IICA, 2008).

    Métodos IICA para planificar el desarrollo sostenible territorial (biograma, índice de desarrollo sostenible, planificación).

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/Gestion del desarrollo sostenible en territorios rurales metodos para la planificacion.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_territorio(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), doc_iica2006_prosp(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_iica2003_sinop(profundidad + 1), doc_iica2005_mx(profundidad + 1)]
    return _nodo("documento", "d:IICA2008-SEPUL", "Gestión del desarrollo sostenible en territorios rurales: métodos para la planificación", "Métodos IICA para planificar el desarrollo sostenible territorial (biograma, índice de desarrollo sostenible, planificación).", vecinos,
                 institucion="IICA", anio="2008", texto="DTR_textos/02_Gestion_territorial/Gestion del desarrollo sostenible en territorios rurales metodos para la planificacion.txt")

def doc_gypp2015_edtr(profundidad=0):
    """Documento: Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla (Gestión y Política Pública (CIDE), 2015).

    Compara la institucionalidad y participación en dos territorios de la EDTR (Brasil y Tlaxcala).

    Tipo: Artículo académico. Escala: Local (Brasil; México).
    Texto: DTR_textos/02_Gestion_territorial/GyPP_2015_Estructura_institucional_EDTR_Parana_Huamantla.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_gestion_y_politica_publica_cide(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_pec(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_territorio(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_participacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_institucionalidad(profundidad + 1), doc_iica2012_extgt(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_iica2005_mx(profundidad + 1)]
    return _nodo("documento", "d:GYPP2015-EDTR", "Estructura institucional y participación de actores en la estrategia de desarrollo territorial rural: Paraná Centro y Huamantla", "Compara la institucionalidad y participación en dos territorios de la EDTR (Brasil y Tlaxcala).", vecinos,
                 institucion="Gestión y Política Pública (CIDE)", anio="2015", texto="DTR_textos/02_Gestion_territorial/GyPP_2015_Estructura_institucional_EDTR_Parana_Huamantla.txt")

def doc_gypp2018_redgtd(profundidad=0):
    """Documento: Las redes de conocimiento para la gestión territorial: el caso de la Red GTD (Gestión y Política Pública (CIDE), 2018).

    Sistematiza la Red de Gestión Territorial para el Desarrollo Rural de México como red de conocimiento.

    Tipo: Artículo académico. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/GyPP_2018_Redes_de_conocimiento_gestion_territorial_Red_GTD.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_gestion_y_politica_publica_cide(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_territorio(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_ocde2011_ext(profundidad + 1)]
    return _nodo("documento", "d:GYPP2018-REDGTD", "Las redes de conocimiento para la gestión territorial: el caso de la Red GTD", "Sistematiza la Red de Gestión Territorial para el Desarrollo Rural de México como red de conocimiento.", vecinos,
                 institucion="Gestión y Política Pública (CIDE)", anio="2018", texto="DTR_textos/02_Gestion_territorial/GyPP_2018_Redes_de_conocimiento_gestion_territorial_Red_GTD.txt")

def doc_iica2011_edt(profundidad=0):
    """Documento: Seguimiento a la Estrategia de Desarrollo Territorial (IICA; INCA Rural; Red GTD, 2011).

    Seguimiento de la Estrategia de Desarrollo Territorial impulsada por SAGARPA-INCA Rural con apoyo IICA.

    Tipo: Evaluación. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/IICA-INCA_Rural-RedGTD_2011_Seguimiento_Estrategia_Desarrollo_Territorial.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), institucion_inca_rural(profundidad + 1), institucion_red_gtd(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_pec(profundidad + 1), concepto_red_gtd(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_pesa(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_adr(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_municipio(profundidad + 1), concepto_cecs(profundidad + 1), concepto_ute(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_extensionismo(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:IICA2011-EDT", "Seguimiento a la Estrategia de Desarrollo Territorial", "Seguimiento de la Estrategia de Desarrollo Territorial impulsada por SAGARPA-INCA Rural con apoyo IICA.", vecinos,
                 institucion="IICA; INCA Rural; Red GTD", anio="2011", texto="DTR_textos/02_Gestion_territorial/IICA-INCA_Rural-RedGTD_2011_Seguimiento_Estrategia_Desarrollo_Territorial.txt")

def doc_iica2003_sinop(profundidad=0):
    """Documento: Desarrollo rural sostenible: enfoque territorial (sinopsis) (IICA, 2003).

    Síntesis del enfoque territorial IICA: visión holística, multidimensional y centrada en las personas.

    Tipo: Ficha técnica. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/IICA_2003_Desarrollo_rural_sostenible_enfoque_territorial_sinopsis.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_territorio(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), doc_iica2008_sepul(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_iica2006_prosp(profundidad + 1)]
    return _nodo("documento", "d:IICA2003-SINOP", "Desarrollo rural sostenible: enfoque territorial (sinopsis)", "Síntesis del enfoque territorial IICA: visión holística, multidimensional y centrada en las personas.", vecinos,
                 institucion="IICA", anio="2003", texto="DTR_textos/02_Gestion_territorial/IICA_2003_Desarrollo_rural_sostenible_enfoque_territorial_sinopsis.txt")

def doc_iica2003_et(profundidad=0):
    """Documento: El enfoque territorial del desarrollo rural (IICA, 2003).

    Texto fundacional del enfoque territorial IICA: dimensiones, multisectorialidad, capitales y gestión del territorio.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/IICA_2003_El_enfoque_territorial_del_desarrollo_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_territorio(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_iica2003_sinop(profundidad + 1)]
    return _nodo("documento", "d:IICA2003-ET", "El enfoque territorial del desarrollo rural", "Texto fundacional del enfoque territorial IICA: dimensiones, multisectorialidad, capitales y gestión del territorio.", vecinos,
                 institucion="IICA", anio="2003", texto="DTR_textos/02_Gestion_territorial/IICA_2003_El_enfoque_territorial_del_desarrollo_rural.txt")

def doc_iica2005_mx(profundidad=0):
    """Documento: Construyendo el desarrollo rural sustentable en los territorios de México (IICA, 2005).

    Aplica el enfoque territorial a la LDRS mexicana: consejos, distritos, PEC y gestión territorial.

    Tipo: Marco conceptual. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/IICA_2005_Construyendo_el_DRS_en_los_territorios_de_Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_municipio(profundidad + 1), concepto_territorio(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_pec(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_indicadores(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:IICA2005-MX", "Construyendo el desarrollo rural sustentable en los territorios de México", "Aplica el enfoque territorial a la LDRS mexicana: consejos, distritos, PEC y gestión territorial.", vecinos,
                 institucion="IICA", anio="2005", texto="DTR_textos/02_Gestion_territorial/IICA_2005_Construyendo_el_DRS_en_los_territorios_de_Mexico.txt")

def doc_iica2006_prosp(profundidad=0):
    """Documento: Políticas para la prosperidad rural (IICA, 2006).

    Contribución de la agricultura y los territorios rurales al empleo y la reducción de la pobreza.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/IICA_2006_Politicas_para_la_prosperidad_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_territorio(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_financiamiento(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_genero(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), doc_iica2008_sepul(profundidad + 1), doc_iica2003_sinop(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_iica2005_mx(profundidad + 1)]
    return _nodo("documento", "d:IICA2006-PROSP", "Políticas para la prosperidad rural", "Contribución de la agricultura y los territorios rurales al empleo y la reducción de la pobreza.", vecinos,
                 institucion="IICA", anio="2006", texto="DTR_textos/02_Gestion_territorial/IICA_2006_Politicas_para_la_prosperidad_rural.txt")

def doc_rimisp2004_dtr(profundidad=0):
    """Documento: Desarrollo territorial rural (RIMISP; FIDA; BID, 2004).

    Texto clásico del DTR: transformación productiva e institucional simultáneas en un territorio rural.

    Tipo: Marco conceptual. Escala: Regional (ALC).
    Texto: DTR_textos/02_Gestion_territorial/RIMISP_2004_Schejtman_Berdegue_Desarrollo_territorial_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_rimisp(profundidad + 1), institucion_fida(profundidad + 1), institucion_bid(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_territorio(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_organizacion_productores(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:RIMISP2004-DTR", "Desarrollo territorial rural", "Texto clásico del DTR: transformación productiva e institucional simultáneas en un territorio rural.", vecinos,
                 institucion="RIMISP; FIDA; BID", anio="2004", texto="DTR_textos/02_Gestion_territorial/RIMISP_2004_Schejtman_Berdegue_Desarrollo_territorial_rural.txt")

def doc_rimisp2009_cat(profundidad=0):
    """Documento: Catastro de políticas y programas de desarrollo territorial rural en México (RIMISP, 2009).

    Inventario de políticas y programas federales con enfoque territorial en México (programa DTR de RIMISP).

    Tipo: Inventario de políticas. Escala: Nacional (México).
    Texto: DTR_textos/02_Gestion_territorial/RIMISP_2009_Catastro_politicas_DTR_Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_rimisp(profundidad + 1), concepto_pesa(profundidad + 1), concepto_forestal(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_municipio(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_adr(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_cecs(profundidad + 1), concepto_plan_territorial(profundidad + 1)]
    return _nodo("documento", "d:RIMISP2009-CAT", "Catastro de políticas y programas de desarrollo territorial rural en México", "Inventario de políticas y programas federales con enfoque territorial en México (programa DTR de RIMISP).", vecinos,
                 institucion="RIMISP", anio="2009", texto="DTR_textos/02_Gestion_territorial/RIMISP_2009_Catastro_politicas_DTR_Mexico.txt")

def doc_fao2015_pesamet(profundidad=0):
    """Documento: Metodología PESA México: manual para agentes de desarrollo rural (FAO; SAGARPA, 2015).

    Manual operativo de la metodología PESA para las ADR: promoción, diagnóstico, planeación y proyectos en zonas marginadas.

    Tipo: Metodología / manual. Escala: Nacional (México).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO-SAGARPA_2015_Metodologia_PESA_Mexico_Manual_agentes_desarrollo_rural.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_participacion(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_escuelas_campo(profundidad + 1), doc_fao2014_pesaexp(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1)]
    return _nodo("documento", "d:FAO2015-PESAMET", "Metodología PESA México: manual para agentes de desarrollo rural", "Manual operativo de la metodología PESA para las ADR: promoción, diagnóstico, planeación y proyectos en zonas marginadas.", vecinos,
                 institucion="FAO; SAGARPA", anio="2015", texto="DTR_textos/03_Metodologias_y_manuales/FAO-SAGARPA_2015_Metodologia_PESA_Mexico_Manual_agentes_desarrollo_rural.txt")

def doc_fao2005_dtpn(profundidad=0):
    """Documento: Desarrollo territorial participativo y negociado (DTPN) (FAO, 2005).

    Enfoque FAO de diálogo y negociación entre actores para construir pactos territoriales.

    Tipo: Metodología / manual. Escala: Global (Global).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2005_DTPN_Desarrollo_territorial_participativo_y_negociado.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_dtpn(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_participacion(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_forestal(profundidad + 1)]
    return _nodo("documento", "d:FAO2005-DTPN", "Desarrollo territorial participativo y negociado (DTPN)", "Enfoque FAO de diálogo y negociación entre actores para construir pactos territoriales.", vecinos,
                 institucion="FAO", anio="2005", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2005_DTPN_Desarrollo_territorial_participativo_y_negociado.txt")

def doc_fao2009_eca(profundidad=0):
    """Documento: Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria (FAO (PESA Nicaragua), 2009).

    Guía para facilitadores de Escuelas de Campo (ECA) en extensión agropecuaria.

    Tipo: Metodología / manual. Escala: Nacional (Nicaragua).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2009_Guia_escuelas_de_campo_para_facilitadores_extension.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao_pesa_nicaragua(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_pesa(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_mercados(profundidad + 1), concepto_participacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_genero(profundidad + 1)]
    return _nodo("documento", "d:FAO2009-ECA", "Guía metodológica de escuelas de campo para facilitadores en el proceso de extensión agropecuaria", "Guía para facilitadores de Escuelas de Campo (ECA) en extensión agropecuaria.", vecinos,
                 institucion="FAO (PESA Nicaragua)", anio="2009", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2009_Guia_escuelas_de_campo_para_facilitadores_extension.txt")

def doc_fao2011_eca(profundidad=0):
    """Documento: Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar) (FAO, 2011).

    Principios y pasos para establecer ECA en el Plan de Agricultura Familiar salvadoreño.

    Tipo: Metodología / manual. Escala: Nacional (El Salvador).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2011_Guia_para_el_establecimiento_de_escuelas_de_campo.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_mercados(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_genero(profundidad + 1), concepto_forestal(profundidad + 1), concepto_indicadores(profundidad + 1), doc_fao2022_ecasan(profundidad + 1)]
    return _nodo("documento", "d:FAO2011-ECA", "Guía para el establecimiento de escuelas de campo (Plan de Agricultura Familiar)", "Principios y pasos para establecer ECA en el Plan de Agricultura Familiar salvadoreño.", vecinos,
                 institucion="FAO", anio="2011", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2011_Guia_para_el_establecimiento_de_escuelas_de_campo.txt")

def doc_fao2013_dtpn(profundidad=0):
    """Documento: DTPN: la facilitación para la gobernanza territorial (FAO, 2013).

    Desarrolla el rol del facilitador en el DTPN para la gobernanza territorial.

    Tipo: Metodología / manual. Escala: Global (Global).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2013_DTPN_Facilitacion_para_la_gobernanza_territorial.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_dtpn(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_participacion(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_forestal(profundidad + 1), concepto_nutricion(profundidad + 1), doc_fao2005_dtpn(profundidad + 1)]
    return _nodo("documento", "d:FAO2013-DTPN", "DTPN: la facilitación para la gobernanza territorial", "Desarrolla el rol del facilitador en el DTPN para la gobernanza territorial.", vecinos,
                 institucion="FAO", anio="2013", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2013_DTPN_Facilitacion_para_la_gobernanza_territorial.txt")

def doc_fao2013_etp(profundidad=0):
    """Documento: Enfoque territorial participativo (FAO, 2013).

    Metodología para diseñar emprendimientos articuladores ligados a la soberanía y seguridad alimentaria en Paraguay.

    Tipo: Metodología / manual. Escala: Nacional (Paraguay).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2013_Enfoque_territorial_participativo.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_participacion(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_mercados(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_ganaderia(profundidad + 1), doc_fao2005_dtpn(profundidad + 1)]
    return _nodo("documento", "d:FAO2013-ETP", "Enfoque territorial participativo", "Metodología para diseñar emprendimientos articuladores ligados a la soberanía y seguridad alimentaria en Paraguay.", vecinos,
                 institucion="FAO", anio="2013", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2013_Enfoque_territorial_participativo.txt")

def doc_fao2015_ecasilvo(profundidad=0):
    """Documento: Guía metodológica para ECA en sistemas silvopastoriles agroecológicos (FAO, 2015).

    Implementación de ECA para sistemas silvopastoriles agroecológicos.

    Tipo: Metodología / manual. Escala: Nacional (Colombia).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2015_Guia_escuelas_de_campo_sistemas_silvopastoriles.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_forestal(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_municipio(profundidad + 1), concepto_juventud(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_participacion(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1)]
    return _nodo("documento", "d:FAO2015-ECASILVO", "Guía metodológica para ECA en sistemas silvopastoriles agroecológicos", "Implementación de ECA para sistemas silvopastoriles agroecológicos.", vecinos,
                 institucion="FAO", anio="2015", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2015_Guia_escuelas_de_campo_sistemas_silvopastoriles.txt")

def doc_fao2022_ecasan(profundidad=0):
    """Documento: Guía para el establecimiento de escuelas de campo con enfoque de SAN (FAO, 2022).

    ECA con enfoque de seguridad alimentaria y nutricional.

    Tipo: Metodología / manual. Escala: Nacional (El Salvador).
    Texto: DTR_textos/03_Metodologias_y_manuales/FAO_2022_Guia_escuelas_de_campo_seguridad_alimentaria_y_nutricional.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_genero(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_participacion(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), doc_fao2011_eca(profundidad + 1), doc_fao2022_munsan(profundidad + 1)]
    return _nodo("documento", "d:FAO2022-ECASAN", "Guía para el establecimiento de escuelas de campo con enfoque de SAN", "ECA con enfoque de seguridad alimentaria y nutricional.", vecinos,
                 institucion="FAO", anio="2022", texto="DTR_textos/03_Metodologias_y_manuales/FAO_2022_Guia_escuelas_de_campo_seguridad_alimentaria_y_nutricional.txt")

def doc_iica2017_siget4(profundidad=0):
    """Documento: SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales (IICA, 2017).

    Fascículo SiGET sobre tareas estratégicas: visión, agenda y plan territorial, articulación de actores.

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/03_Metodologias_y_manuales/IICA_2017_SiGET_4_Tareas_estrategicas_gestion_territorios_rurales.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_siget(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_territorio(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_participacion(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_indicadores(profundidad + 1), doc_iica2017_siget5(profundidad + 1), doc_iica2016_siget1(profundidad + 1), doc_iica2008_sepul(profundidad + 1)]
    return _nodo("documento", "d:IICA2017-SIGET4", "SiGET 4: Tareas estratégicas para la gestión del desarrollo de los territorios rurales", "Fascículo SiGET sobre tareas estratégicas: visión, agenda y plan territorial, articulación de actores.", vecinos,
                 institucion="IICA", anio="2017", texto="DTR_textos/03_Metodologias_y_manuales/IICA_2017_SiGET_4_Tareas_estrategicas_gestion_territorios_rurales.txt")

def doc_iica2017_siget5(profundidad=0):
    """Documento: SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales (IICA, 2017).

    Fascículo SiGET sobre tareas operativas: organización, proyectos, seguimiento y aprendizaje.

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/03_Metodologias_y_manuales/IICA_2017_SiGET_5_Tareas_operativas_gestion_social_territorios.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_siget(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_territorio(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_dtpn(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_descentralizacion(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_indicadores(profundidad + 1), doc_iica2017_siget4(profundidad + 1), doc_iica2016_siget1(profundidad + 1), doc_iica2003_et(profundidad + 1), doc_fao2005_dtpn(profundidad + 1), doc_iica2005_mx(profundidad + 1)]
    return _nodo("documento", "d:IICA2017-SIGET5", "SiGET 5: Tareas operativas en la gestión social del desarrollo de los territorios rurales", "Fascículo SiGET sobre tareas operativas: organización, proyectos, seguimiento y aprendizaje.", vecinos,
                 institucion="IICA", anio="2017", texto="DTR_textos/03_Metodologias_y_manuales/IICA_2017_SiGET_5_Tareas_operativas_gestion_social_territorios.txt")

def doc_iica2016_siget1(profundidad=0):
    """Documento: SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales (IICA, 2016).

    Fascículo introductorio del SiGET: ciclo de gestión territorial y sistemas territoriales de agricultura familiar.

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/03_Metodologias_y_manuales/Introduccion al proceso de gestion del desarrollo de los territorios rurales.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_iica(profundidad + 1), concepto_siget(profundidad + 1), concepto_ciclo_gestion(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_territorio(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_identidad_territorial(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_gestion_conocimiento(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_estrategia_desarrollo_territorial(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_sistematizacion(profundidad + 1), doc_fao2015_ir(profundidad + 1), doc_iica2003_et(profundidad + 1)]
    return _nodo("documento", "d:IICA2016-SIGET1", "SiGET 1: Introducción al proceso de gestión del desarrollo de los territorios rurales", "Fascículo introductorio del SiGET: ciclo de gestión territorial y sistemas territoriales de agricultura familiar.", vecinos,
                 institucion="IICA", anio="2016", texto="DTR_textos/03_Metodologias_y_manuales/Introduccion al proceso de gestion del desarrollo de los territorios rurales.txt")

def doc_sagarpa2012_utep(profundidad=0):
    """Documento: Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP) (SAGARPA; INIFAP, 2012).

    Propuesta metodológica de la UTEP para el extensionismo pecuario (GGAVATT y modelos productivos).

    Tipo: Normativa / lineamientos. Escala: Nacional (México).
    Texto: DTR_textos/03_Metodologias_y_manuales/SAGARPA_2012_Lineamientos_operativos_UTEP.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), institucion_inifap(profundidad + 1), concepto_ute(profundidad + 1), concepto_cecs(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_forestal(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_agroecologia(profundidad + 1), doc_sagarpa_cecs(profundidad + 1), doc_sagarpa2012_ute(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA2012-UTEP", "Lineamientos operativos de la Unidad Técnica Especializada Pecuaria (UTEP)", "Propuesta metodológica de la UTEP para el extensionismo pecuario (GGAVATT y modelos productivos).", vecinos,
                 institucion="SAGARPA; INIFAP", anio="2012", texto="DTR_textos/03_Metodologias_y_manuales/SAGARPA_2012_Lineamientos_operativos_UTEP.txt")

def doc_sagarpa2012_ute(profundidad=0):
    """Documento: Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos (SAGARPA; INCA Rural, 2012).

    Lineamientos para la gestión de modelos productivos por sistema producto en el componente de extensionismo.

    Tipo: Normativa / lineamientos. Escala: Nacional (México).
    Texto: DTR_textos/03_Metodologias_y_manuales/SAGARPA_Lineamientos_operativos_UTE_gestion_de_modelos.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), institucion_inca_rural(profundidad + 1), concepto_cecs(profundidad + 1), concepto_ute(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_ldrs(profundidad + 1), concepto_planeacion_participativa(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_concertacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_sagarpa_cecs(profundidad + 1), doc_iica2013_casos(profundidad + 1), doc_sagarpa2012_utep(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA2012-UTE", "Lineamientos operativos de la UTE Agrícola / Sistemas Producto: gestión de modelos productivos", "Lineamientos para la gestión de modelos productivos por sistema producto en el componente de extensionismo.", vecinos,
                 institucion="SAGARPA; INCA Rural", anio="2012", texto="DTR_textos/03_Metodologias_y_manuales/SAGARPA_Lineamientos_operativos_UTE_gestion_de_modelos.txt")

def doc_coneval2022_ppb(profundidad=0):
    """Documento: Evaluación de procesos del programa Producción para el Bienestar (CONEVAL; Chapingo, 2022).

    Evaluación de procesos del programa insignia de apoyo directo a productores (incluye acompañamiento técnico).

    Tipo: Evaluación. Escala: Nacional (México).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/CONEVAL-Chapingo_2022_Evaluacion_procesos_Produccion_para_el_Bienestar.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_coneval(profundidad + 1), institucion_chapingo(profundidad + 1), concepto_produccion_bienestar(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_cafe(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_productor_a_productor(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_municipio(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_juventud(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_planeacion_participativa(profundidad + 1)]
    return _nodo("documento", "d:CONEVAL2022-PPB", "Evaluación de procesos del programa Producción para el Bienestar", "Evaluación de procesos del programa insignia de apoyo directo a productores (incluye acompañamiento técnico).", vecinos,
                 institucion="CONEVAL; Chapingo", anio="2022", texto="DTR_textos/04_Politicas_y_evaluaciones/CONEVAL-Chapingo_2022_Evaluacion_procesos_Produccion_para_el_Bienestar.txt")

def doc_fao2013_pob(profundidad=0):
    """Documento: Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II) (FAO, 2013).

    Estudios de país sobre pobreza rural y efectividad de las políticas públicas.

    Tipo: Estudio comparado. Escala: Regional (ALC).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/FAO_2013_Pobreza_rural_y_politicas_publicas_ALC.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_rural_urbano(profundidad + 1), concepto_empleo_no_agricola(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_genero(profundidad + 1), concepto_juventud(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_financiamiento(profundidad + 1), concepto_capitales_territoriales(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_transformacion_productiva(profundidad + 1), concepto_descentralizacion(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1)]
    return _nodo("documento", "d:FAO2013-POB", "Pobreza rural y políticas públicas en América Latina y el Caribe (Tomo II)", "Estudios de país sobre pobreza rural y efectividad de las políticas públicas.", vecinos,
                 institucion="FAO", anio="2013", texto="DTR_textos/04_Politicas_y_evaluaciones/FAO_2013_Pobreza_rural_y_politicas_publicas_ALC.txt")

def doc_sader2026_ps(profundidad=0):
    """Documento: Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance (SADER, 2026).

    Avance de objetivos e indicadores del programa sectorial agropecuario vigente.

    Tipo: Política / normativa. Escala: Nacional (México).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/SADER_2026_Programa_sectorial_2025-2030_avance.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sader(profundidad + 1), concepto_produccion_bienestar(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_cafe(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_mercados(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), concepto_genero(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_indicadores(profundidad + 1), doc_sader2026_rop(profundidad + 1)]
    return _nodo("documento", "d:SADER2026-PS", "Programa Sectorial de Agricultura y Desarrollo Rural 2025-2030: informe de avance", "Avance de objetivos e indicadores del programa sectorial agropecuario vigente.", vecinos,
                 institucion="SADER", anio="2026", texto="DTR_textos/04_Politicas_y_evaluaciones/SADER_2026_Programa_sectorial_2025-2030_avance.txt")

def doc_sader2026_rop(profundidad=0):
    """Documento: Reglas de operación del programa Producción para el Bienestar 2026 (SADER, 2026).

    Reglas de operación vigentes (DOF 30/12/2025) del programa Producción para el Bienestar.

    Tipo: Política / normativa. Escala: Nacional (México).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/SADER_2026_Reglas_de_operacion_Produccion_para_el_Bienestar.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sader(profundidad + 1), concepto_produccion_bienestar(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_cafe(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_extension_digital(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_genero(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_municipio(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_mercados(profundidad + 1), concepto_participacion(profundidad + 1), doc_sader2026_ps(profundidad + 1)]
    return _nodo("documento", "d:SADER2026-ROP", "Reglas de operación del programa Producción para el Bienestar 2026", "Reglas de operación vigentes (DOF 30/12/2025) del programa Producción para el Bienestar.", vecinos,
                 institucion="SADER", anio="2026", texto="DTR_textos/04_Politicas_y_evaluaciones/SADER_2026_Reglas_de_operacion_Produccion_para_el_Bienestar.txt")

def doc_sagarpa2014_eval(profundidad=0):
    """Documento: Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013 (SAGARPA; FAO, 2014).

    Evaluación estatal de resultados del componente de capacidades y extensionismo.

    Tipo: Evaluación. Escala: Estatal (México (Veracruz)).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2014_Componente_capacidades_y_extensionismo_Informe_final_2013.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), institucion_fao(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_cecs(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_cafe(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_transferencia_tecnologia(profundidad + 1), doc_iica2012_extgt(profundidad + 1), doc_ocde2011_ext(profundidad + 1), doc_iica2017_extter(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA2014-EVAL", "Evaluación de resultados del Componente Desarrollo de Capacidades y Extensionismo Rural 2013", "Evaluación estatal de resultados del componente de capacidades y extensionismo.", vecinos,
                 institucion="SAGARPA; FAO", anio="2014", texto="DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2014_Componente_capacidades_y_extensionismo_Informe_final_2013.txt")

def doc_sagarpa2017_chis(profundidad=0):
    """Documento: Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas (SAGARPA; FAO, 2017).

    Análisis de procesos del componente de extensionismo del Programa de Apoyo a Pequeños Productores en Chiapas.

    Tipo: Evaluación. Escala: Estatal (México (Chiapas)).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Chiapas.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), institucion_fao(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_cafe(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_cohesion_territorial(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_mercados(profundidad + 1), concepto_pobreza(profundidad + 1), doc_iica2017_extter(profundidad + 1), doc_rimisp2018_mod(profundidad + 1), doc_sagarpa2017_mex(profundidad + 1), doc_ocde2011_ext(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA2017-CHIS", "Análisis de procesos del Componente Extensionismo 2016-2017: Chiapas", "Análisis de procesos del componente de extensionismo del Programa de Apoyo a Pequeños Productores en Chiapas.", vecinos,
                 institucion="SAGARPA; FAO", anio="2017", texto="DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Chiapas.txt")

def doc_sagarpa2017_mex(profundidad=0):
    """Documento: Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México (SAGARPA; FAO, 2017).

    Análisis de procesos del componente de extensionismo en el Estado de México.

    Tipo: Evaluación. Escala: Estatal (México (Edomex)).
    Texto: DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Edomex.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_sagarpa(profundidad + 1), institucion_fao(profundidad + 1), concepto_componente_extensionismo(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_pequenos_productores(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_cafe(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_municipio(profundidad + 1), concepto_organizacion_productores(profundidad + 1), doc_sagarpa2017_chis(profundidad + 1), doc_iica2017_extter(profundidad + 1)]
    return _nodo("documento", "d:SAGARPA2017-MEX", "Análisis de procesos del Componente Extensionismo 2016-2017: Estado de México", "Análisis de procesos del componente de extensionismo en el Estado de México.", vecinos,
                 institucion="SAGARPA; FAO", anio="2017", texto="DTR_textos/04_Politicas_y_evaluaciones/SAGARPA-FAO_2017_Analisis_procesos_Componente_Extensionismo_Edomex.txt")

def doc_coneval2015_pesa(profundidad=0):
    """Documento: Diseño de evaluación del PESA (CONEVAL, 2015).

    Propuesta de diseño para evaluar el Proyecto Estratégico de Seguridad Alimentaria.

    Tipo: Evaluación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/CONEVAL_2015_Diseno_de_evaluacion_PESA.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_coneval(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), doc_ager2020_adr(profundidad + 1), doc_fao2015_pesamet(profundidad + 1), doc_ea2017_pesa(profundidad + 1), doc_fao2014_pesaexp(profundidad + 1), doc_tlax2016_pesa(profundidad + 1)]
    return _nodo("documento", "d:CONEVAL2015-PESA", "Diseño de evaluación del PESA", "Propuesta de diseño para evaluar el Proyecto Estratégico de Seguridad Alimentaria.", vecinos,
                 institucion="CONEVAL", anio="2015", texto="DTR_textos/05_Planeacion_ESAN_y_planes/CONEVAL_2015_Diseno_de_evaluacion_PESA.txt")

def doc_ea2017_pesa(profundidad=0):
    """Documento: El PESA ante el recorte presupuestal 2017 (Economía Actual (UAEMex), 2017).

    Analiza el impacto del recorte presupuestal 2017 sobre el PESA y los programas alimentarios.

    Tipo: Artículo académico. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/EconomiaActual_2017_PESA_ante_recorte_presupuestal.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_economia_actual_uaemex(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), doc_coneval2015_pesa(profundidad + 1), doc_tlax2016_pesa(profundidad + 1), doc_fao2014_pesaexp(profundidad + 1)]
    return _nodo("documento", "d:EA2017-PESA", "El PESA ante el recorte presupuestal 2017", "Analiza el impacto del recorte presupuestal 2017 sobre el PESA y los programas alimentarios.", vecinos,
                 institucion="Economía Actual (UAEMex)", anio="2017", texto="DTR_textos/05_Planeacion_ESAN_y_planes/EconomiaActual_2017_PESA_ante_recorte_presupuestal.txt")

def doc_fao2004_sist(profundidad=0):
    """Documento: Guía metodológica de sistematización (FAO (PESA Centroamérica), 2004).

    Guía para sistematizar experiencias de proyectos de seguridad alimentaria.

    Tipo: Metodología / manual. Escala: Regional (Centroamérica).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2004_Guia_metodologica_de_sistematizacion.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao_pesa_centroamerica(profundidad + 1), concepto_pesa(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_escuelas_campo(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_participacion(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_genero(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_innovacion(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_indicadores(profundidad + 1)]
    return _nodo("documento", "d:FAO2004-SIST", "Guía metodológica de sistematización", "Guía para sistematizar experiencias de proyectos de seguridad alimentaria.", vecinos,
                 institucion="FAO (PESA Centroamérica)", anio="2004", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2004_Guia_metodologica_de_sistematizacion.txt")

def doc_fao2008_drp(profundidad=0):
    """Documento: Diagnóstico rural participativo y planificación comunitaria (FAO (PESA Nicaragua); INSFOP, 2008).

    Herramientas de DRP y planificación comunitaria para promotores.

    Tipo: Metodología / manual. Escala: Nacional (Nicaragua).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2008_Diagnostico_rural_participativo_y_planificacion_comunitaria.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao_pesa_nicaragua(profundidad + 1), institucion_insfop(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_forestal(profundidad + 1), concepto_participacion(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_genero(profundidad + 1), concepto_municipio(profundidad + 1)]
    return _nodo("documento", "d:FAO2008-DRP", "Diagnóstico rural participativo y planificación comunitaria", "Herramientas de DRP y planificación comunitaria para promotores.", vecinos,
                 institucion="FAO (PESA Nicaragua); INSFOP", anio="2008", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2008_Diagnostico_rural_participativo_y_planificacion_comunitaria.txt")

def doc_fao2012_elcsa(profundidad=0):
    """Documento: Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA) (FAO, 2012).

    Manual de uso y aplicación de la escala ELCSA para medir inseguridad alimentaria en hogares.

    Tipo: Metodología / manual. Escala: Regional (ALC).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Escala_ELCSA_seguridad_alimentaria.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_elcsa(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_politica_publica(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_municipio(profundidad + 1), concepto_genero(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1)]
    return _nodo("documento", "d:FAO2012-ELCSA", "Escala Latinoamericana y Caribeña de Seguridad Alimentaria (ELCSA)", "Manual de uso y aplicación de la escala ELCSA para medir inseguridad alimentaria en hogares.", vecinos,
                 institucion="FAO", anio="2012", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Escala_ELCSA_seguridad_alimentaria.txt")

def doc_fao2012_sanmun(profundidad=0):
    """Documento: Modelo de intervención en SAN a nivel municipal (San Juan de Limay) (FAO (PESA Nicaragua), 2012).

    Sistematización de un modelo municipal de gestión de la seguridad alimentaria y nutricional.

    Tipo: Estudio de caso. Escala: Municipal (Nicaragua).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Modelo_intervencion_SAN_nivel_municipal.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao_pesa_nicaragua(profundidad + 1), concepto_pesa(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_municipio(profundidad + 1), concepto_diagnostico_participativo(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_mercados(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_agroecologia(profundidad + 1), concepto_genero(profundidad + 1), concepto_juventud(profundidad + 1), concepto_actores_territoriales(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_forestal(profundidad + 1)]
    return _nodo("documento", "d:FAO2012-SANMUN", "Modelo de intervención en SAN a nivel municipal (San Juan de Limay)", "Sistematización de un modelo municipal de gestión de la seguridad alimentaria y nutricional.", vecinos,
                 institucion="FAO (PESA Nicaragua)", anio="2012", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Modelo_intervencion_SAN_nivel_municipal.txt")

def doc_fao2012_huanaco(profundidad=0):
    """Documento: Plan de gestión comunitario y territorial Huañaco Millao (FAO, 2012).

    Plan de gestión de un territorio mapuche (comuna de Ercilla) construido con las comunidades.

    Tipo: Plan territorial. Escala: Local (Chile).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Plan_gestion_comunitario_territorial_Huanaco_Millao.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_forestal(profundidad + 1), concepto_municipio(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_mercados(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_participacion(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_institucionalidad(profundidad + 1), concepto_genero(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1)]
    return _nodo("documento", "d:FAO2012-HUANACO", "Plan de gestión comunitario y territorial Huañaco Millao", "Plan de gestión de un territorio mapuche (comuna de Ercilla) construido con las comunidades.", vecinos,
                 institucion="FAO", anio="2012", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2012_Plan_gestion_comunitario_territorial_Huanaco_Millao.txt")

def doc_fao2013_pansan(profundidad=0):
    """Documento: Panorama de la seguridad alimentaria y nutricional en México 2012 (FAO; SAGARPA, 2013).

    Diagnóstico nacional de SAN: disponibilidad, acceso, consumo y nutrición.

    Tipo: Diagnóstico. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2013_Panorama_SAN_Mexico_2012.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_elcsa(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_gobernanza(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_cafe(profundidad + 1), concepto_multidimensionalidad(profundidad + 1), concepto_municipio(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_genero(profundidad + 1), doc_rimisp2004_dtr(profundidad + 1), doc_fao2012_elcsa(profundidad + 1)]
    return _nodo("documento", "d:FAO2013-PANSAN", "Panorama de la seguridad alimentaria y nutricional en México 2012", "Diagnóstico nacional de SAN: disponibilidad, acceso, consumo y nutrición.", vecinos,
                 institucion="FAO; SAGARPA", anio="2013", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2013_Panorama_SAN_Mexico_2012.txt")

def doc_fao2014_dip1(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo (FAO; SAGARPA, 2014).

    Módulo 1 del diplomado PESA para promotores comunitarios: desarrollo y comunidad.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_1.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_capital_social(profundidad + 1), concepto_juventud(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_mercados(profundidad + 1), concepto_ganaderia(profundidad + 1), doc_fao2014_dip2(profundidad + 1), doc_fao2014_dip4(profundidad + 1), doc_fao2014_dip5(profundidad + 1), doc_fao2014_dip3(profundidad + 1), doc_fao2014_dip6(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP1", "Diplomado en promoción comunitaria, Manual 1: Entrando al camino del desarrollo", "Módulo 1 del diplomado PESA para promotores comunitarios: desarrollo y comunidad.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_1.txt")

def doc_fao2014_dip2(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio (FAO; SAGARPA, 2014).

    Módulo 2: rol del promotor como agente de cambio.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_2.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_participacion(profundidad + 1), concepto_juventud(profundidad + 1), concepto_genero(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), doc_fao2014_dip1(profundidad + 1), doc_fao2014_dip3(profundidad + 1), doc_fao2014_dip4(profundidad + 1), doc_fao2014_dip6(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP2", "Diplomado en promoción comunitaria, Manual 2: Aprendiendo a ser agente de cambio", "Módulo 2: rol del promotor como agente de cambio.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_2.txt")

def doc_fao2014_dip3(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad (FAO; SAGARPA, 2014).

    Módulo 3: herramientas de promoción y participación comunitaria.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_3.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_participacion(profundidad + 1), concepto_facilitacion(profundidad + 1), concepto_forestal(profundidad + 1), concepto_genero(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_ganaderia(profundidad + 1), doc_fao2014_dip1(profundidad + 1), doc_fao2014_dip2(profundidad + 1), doc_fao2014_dip6(profundidad + 1), doc_fao2014_dip5(profundidad + 1), doc_fao2014_dip4(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP3", "Diplomado en promoción comunitaria, Manual 3: Promoviendo el cambio en la comunidad", "Módulo 3: herramientas de promoción y participación comunitaria.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_3.txt")

def doc_fao2014_dip4(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad (FAO; SAGARPA, 2014).

    Módulo 4: conceptos y práctica de seguridad alimentaria en la comunidad.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_4_Seguridad_alimentaria.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_pesa(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_cafe(profundidad + 1), concepto_juventud(profundidad + 1), concepto_genero(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_forestal(profundidad + 1), concepto_pobreza(profundidad + 1), doc_fao2014_dip1(profundidad + 1), doc_fao2014_dip2(profundidad + 1), doc_fao2014_dip5(profundidad + 1), doc_fao2014_dip3(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP4", "Diplomado en promoción comunitaria, Manual 4: La seguridad alimentaria en mi comunidad", "Módulo 4: conceptos y práctica de seguridad alimentaria en la comunidad.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_4_Seguridad_alimentaria.txt")

def doc_fao2014_dip5(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar (FAO; SAGARPA, 2014).

    Módulo 5: proyectos y acciones para mejorar el hogar y la comunidad.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_5.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_pesa(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_participacion(profundidad + 1), concepto_adr(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_recursos_naturales(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), doc_fao2014_dip1(profundidad + 1), doc_fao2014_dip3(profundidad + 1), doc_fao2014_dip4(profundidad + 1), doc_fao2014_dip6(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP5", "Diplomado en promoción comunitaria, Manual 5: Lo que podemos hacer para mejorar", "Módulo 5: proyectos y acciones para mejorar el hogar y la comunidad.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_5.txt")

def doc_fao2014_dip6(profundidad=0):
    """Documento: Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo (FAO; SAGARPA, 2014).

    Módulo 6: vinculación con instituciones, redes y mercados.

    Tipo: Material de capacitación. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_6.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_promocion_comunitaria(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_municipio(profundidad + 1), concepto_participacion(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_organizacion_productores(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), doc_fao2014_dip2(profundidad + 1), doc_fao2014_dip3(profundidad + 1), doc_fao2014_dip5(profundidad + 1), doc_fao2014_dip1(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-DIP6", "Diplomado en promoción comunitaria, Manual 6: Tendiendo puentes para el desarrollo", "Módulo 6: vinculación con instituciones, redes y mercados.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Diplomado_promocion_comunitaria_Manual_6.txt")

def doc_fao2014_pesaexp(profundidad=0):
    """Documento: Experiencias del PESA en México (FAO; SAGARPA, 2014).

    Casos de éxito del PESA en hogares, traspatio, agua y mercados.

    Tipo: Estudio de caso. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Experiencias_del_PESA_en_Mexico.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_cafe(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_municipio(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_genero(profundidad + 1), concepto_mercados(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_fao2015_pesamet(profundidad + 1), doc_coneval2015_pesa(profundidad + 1), doc_ea2017_pesa(profundidad + 1)]
    return _nodo("documento", "d:FAO2014-PESAEXP", "Experiencias del PESA en México", "Casos de éxito del PESA en hogares, traspatio, agua y mercados.", vecinos,
                 institucion="FAO; SAGARPA", anio="2014", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2014_Experiencias_del_PESA_en_Mexico.txt")

def doc_fao2017_pesa15(profundidad=0):
    """Documento: 15 años del PESA en México (FAO; SAGARPA, 2017).

    Síntesis de resultados de 15 años del PESA (2002-2017).

    Tipo: Ficha técnica. Escala: Nacional (México).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2017_15_anos_de_PESA.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), institucion_sagarpa(profundidad + 1)]
    return _nodo("documento", "d:FAO2017-PESA15", "15 años del PESA en México", "Síntesis de resultados de 15 años del PESA (2002-2017).", vecinos,
                 institucion="FAO; SAGARPA", anio="2017", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2017_15_anos_de_PESA.txt")

def doc_fao2022_munsan(profundidad=0):
    """Documento: Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador (FAO, 2022).

    Caja de herramientas Mesoamérica sin Hambre: gestión municipal de la SAN.

    Tipo: Estudio de caso. Escala: Municipal (El Salvador).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2022_Gestion_municipal_SAN_y_agricultura_familiar.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_fao(profundidad + 1), concepto_agricultura_familiar(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_cambio_climatico(profundidad + 1), concepto_municipio(profundidad + 1), concepto_extensionismo(profundidad + 1), concepto_extensionistas(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_enfoque_territorial(profundidad + 1), concepto_sistematizacion(profundidad + 1), concepto_forestal(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), doc_fao2022_ecasan(profundidad + 1)]
    return _nodo("documento", "d:FAO2022-MUNSAN", "Gestión municipal en SAN y agricultura familiar: la experiencia de El Salvador", "Caja de herramientas Mesoamérica sin Hambre: gestión municipal de la SAN.", vecinos,
                 institucion="FAO", anio="2022", texto="DTR_textos/05_Planeacion_ESAN_y_planes/FAO_2022_Gestion_municipal_SAN_y_agricultura_familiar.txt")

def doc_oax2008_pmdrs(profundidad=0):
    """Documento: Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec (Municipio de San Francisco Ozolotepec, 2008).

    Ejemplo de PMDRS elaborado con el CMDRS conforme a la LDRS.

    Tipo: Plan territorial. Escala: Municipal (México (Oaxaca)).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/Oaxaca_2008_PMDRS_San_Francisco_Ozolotepec.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_municipio_de_san_francisco_ozolotepec(profundidad + 1), concepto_plan_territorial(profundidad + 1), concepto_consejos_drs(profundidad + 1), concepto_cafe(profundidad + 1), concepto_municipio(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_forestal(profundidad + 1), concepto_desarrollo_sostenible(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_cadenas_valor(profundidad + 1), concepto_genero(profundidad + 1), concepto_desarrollo_capacidades(profundidad + 1), concepto_proyectos_productivos(profundidad + 1), concepto_pueblos_indigenas(profundidad + 1), concepto_transformacion_productiva(profundidad + 1)]
    return _nodo("documento", "d:OAX2008-PMDRS", "Plan Municipal de Desarrollo Rural Sustentable 2008-2010, San Francisco Ozolotepec", "Ejemplo de PMDRS elaborado con el CMDRS conforme a la LDRS.", vecinos,
                 institucion="Municipio de San Francisco Ozolotepec", anio="2008", texto="DTR_textos/05_Planeacion_ESAN_y_planes/Oaxaca_2008_PMDRS_San_Francisco_Ozolotepec.txt")

def doc_tlax2016_pesa(profundidad=0):
    """Documento: Evaluación integral del desempeño del PESA 2015 en Tlaxcala (El Colegio de Tlaxcala; Gobierno de Tlaxcala, 2016).

    Evaluación estatal de desempeño del PESA, ejercicio 2015.

    Tipo: Evaluación. Escala: Estatal (México (Tlaxcala)).
    Texto: DTR_textos/05_Planeacion_ESAN_y_planes/Tlaxcala_2016_Evaluacion_integral_PESA_2015.txt
    """
    vecinos = []
    if profundidad < 1:
        vecinos = [institucion_el_colegio_de_tlaxcala(profundidad + 1), institucion_gobierno_de_tlaxcala(profundidad + 1), concepto_pesa(profundidad + 1), concepto_adr(profundidad + 1), concepto_focalizacion(profundidad + 1), concepto_agua_suelo(profundidad + 1), concepto_indicadores(profundidad + 1), concepto_pec(profundidad + 1), concepto_traspatio(profundidad + 1), concepto_pobreza(profundidad + 1), concepto_reglas_operacion(profundidad + 1), concepto_seguridad_alimentaria(profundidad + 1), concepto_ganaderia(profundidad + 1), concepto_monitoreo_evaluacion(profundidad + 1), concepto_asistencia_tecnica(profundidad + 1), concepto_nutricion(profundidad + 1), concepto_innovacion(profundidad + 1), doc_fao2015_pesamet(profundidad + 1), doc_coneval2015_pesa(profundidad + 1), doc_ea2017_pesa(profundidad + 1)]
    return _nodo("documento", "d:TLAX2016-PESA", "Evaluación integral del desempeño del PESA 2015 en Tlaxcala", "Evaluación estatal de desempeño del PESA, ejercicio 2015.", vecinos,
                 institucion="El Colegio de Tlaxcala; Gobierno de Tlaxcala", anio="2016", texto="DTR_textos/05_Planeacion_ESAN_y_planes/Tlaxcala_2016_Evaluacion_integral_PESA_2015.txt")

def institucion_iica(profundidad=0):
    """Institución: IICA."""
    return _nodo("institucion", "i:iica", "IICA", "")

def institucion_inca_rural(profundidad=0):
    """Institución: INCA Rural."""
    return _nodo("institucion", "i:inca_rural", "INCA Rural", "")

def institucion_red_gtd(profundidad=0):
    """Institución: Red GTD."""
    return _nodo("institucion", "i:red_gtd", "Red GTD", "")

def institucion_fao(profundidad=0):
    """Institución: FAO."""
    return _nodo("institucion", "i:fao", "FAO", "")

def institucion_bid(profundidad=0):
    """Institución: BID."""
    return _nodo("institucion", "i:bid", "BID", "")

def institucion_chapingo_ciestaam(profundidad=0):
    """Institución: Chapingo (CIESTAAM)."""
    return _nodo("institucion", "i:chapingo_ciestaam", "Chapingo (CIESTAAM)", "")

def institucion_ocde(profundidad=0):
    """Institución: OCDE."""
    return _nodo("institucion", "i:ocde", "OCDE", "")

def institucion_sagarpa(profundidad=0):
    """Institución: SAGARPA."""
    return _nodo("institucion", "i:sagarpa", "SAGARPA", "")

def institucion_rimisp(profundidad=0):
    """Institución: RIMISP."""
    return _nodo("institucion", "i:rimisp", "RIMISP", "")

def institucion_revista_ager(profundidad=0):
    """Institución: Revista Ager."""
    return _nodo("institucion", "i:revista_ager", "Revista Ager", "")

def institucion_comunidad_andina(profundidad=0):
    """Institución: Comunidad Andina."""
    return _nodo("institucion", "i:comunidad_andina", "Comunidad Andina", "")

def institucion_cides_umsa(profundidad=0):
    """Institución: CIDES-UMSA."""
    return _nodo("institucion", "i:cides_umsa", "CIDES-UMSA", "")

def institucion_gestion_y_politica_publica_cide(profundidad=0):
    """Institución: Gestión y Política Pública (CIDE)."""
    return _nodo("institucion", "i:gestion_y_politica_publica_cide", "Gestión y Política Pública (CIDE)", "")

def institucion_fida(profundidad=0):
    """Institución: FIDA."""
    return _nodo("institucion", "i:fida", "FIDA", "")

def institucion_fao_pesa_nicaragua(profundidad=0):
    """Institución: FAO (PESA Nicaragua)."""
    return _nodo("institucion", "i:fao_pesa_nicaragua", "FAO (PESA Nicaragua)", "")

def institucion_inifap(profundidad=0):
    """Institución: INIFAP."""
    return _nodo("institucion", "i:inifap", "INIFAP", "")

def institucion_coneval(profundidad=0):
    """Institución: CONEVAL."""
    return _nodo("institucion", "i:coneval", "CONEVAL", "")

def institucion_chapingo(profundidad=0):
    """Institución: Chapingo."""
    return _nodo("institucion", "i:chapingo", "Chapingo", "")

def institucion_sader(profundidad=0):
    """Institución: SADER."""
    return _nodo("institucion", "i:sader", "SADER", "")

def institucion_economia_actual_uaemex(profundidad=0):
    """Institución: Economía Actual (UAEMex)."""
    return _nodo("institucion", "i:economia_actual_uaemex", "Economía Actual (UAEMex)", "")

def institucion_fao_pesa_centroamerica(profundidad=0):
    """Institución: FAO (PESA Centroamérica)."""
    return _nodo("institucion", "i:fao_pesa_centroamerica", "FAO (PESA Centroamérica)", "")

def institucion_insfop(profundidad=0):
    """Institución: INSFOP."""
    return _nodo("institucion", "i:insfop", "INSFOP", "")

def institucion_municipio_de_san_francisco_ozolotepec(profundidad=0):
    """Institución: Municipio de San Francisco Ozolotepec."""
    return _nodo("institucion", "i:municipio_de_san_francisco_ozolotepec", "Municipio de San Francisco Ozolotepec", "")

def institucion_el_colegio_de_tlaxcala(profundidad=0):
    """Institución: El Colegio de Tlaxcala."""
    return _nodo("institucion", "i:el_colegio_de_tlaxcala", "El Colegio de Tlaxcala", "")

def institucion_gobierno_de_tlaxcala(profundidad=0):
    """Institución: Gobierno de Tlaxcala."""
    return _nodo("institucion", "i:gobierno_de_tlaxcala", "Gobierno de Tlaxcala", "")

def ruta_fundamentos_del_dtr_empieza_aqui():
    """Ruta de lectura: 1. Fundamentos del DTR (empieza aquí). Lo esencial del enfoque territorial: de la definición IICA al balance regional."""
    pasos = [doc_iica2003_sinop(1), doc_iica2003_et(1), doc_rimisp2004_dtr(1), doc_cides2009_enf(1), doc_iica2006_prosp(1), doc_fao2019_dtr(1)]
    return _nodo("ruta", "r:1", "1. Fundamentos del DTR (empieza aquí)", "Lo esencial del enfoque territorial: de la definición IICA al balance regional.", pasos)

def ruta_dtr_aplicado_a_mexico():
    """Ruta de lectura: 2. DTR aplicado a México. LDRS, consejos, Estrategia de Desarrollo Territorial y Red GTD."""
    pasos = [doc_iica2005_mx(1), doc_rimisp2009_cat(1), doc_iica2011_edt(1), doc_gypp2015_edtr(1), doc_iica2013_casos(1), doc_gypp2018_redgtd(1), doc_oax2008_pmdrs(1)]
    return _nodo("ruta", "r:2", "2. DTR aplicado a México", "LDRS, consejos, Estrategia de Desarrollo Territorial y Red GTD.", pasos)

def ruta_gestion_territorial_paso_a_paso_metodos():
    """Ruta de lectura: 3. Gestión territorial paso a paso (métodos). Del diagnóstico al plan y la facilitación: SiGET, métodos IICA y DTPN-FAO."""
    pasos = [doc_iica2016_siget1(1), doc_iica2017_siget4(1), doc_iica2017_siget5(1), doc_iica2008_sepul(1), doc_fao2005_dtpn(1), doc_fao2013_dtpn(1), doc_fao2008_drp(1), doc_fao2004_sist(1)]
    return _nodo("ruta", "r:3", "3. Gestión territorial paso a paso (métodos)", "Del diagnóstico al plan y la facilitación: SiGET, métodos IICA y DTPN-FAO.", pasos)

def ruta_extensionismo_de_la_transferencia_a_la_gestion_territorial():
    """Ruta de lectura: 4. Extensionismo: de la transferencia a la gestión territorial. Conceptos, diagnóstico OCDE, modelos y extensionismo territorial en México."""
    pasos = [doc_iica2010_extsan(1), doc_ocde2011_ext(1), doc_iica2012_extgt(1), doc_iica2017_extter(1), doc_rimisp2018_mod(1), doc_iica2017_dve(1), doc_iica2018_ofdem(1)]
    return _nodo("ruta", "r:4", "4. Extensionismo: de la transferencia a la gestión territorial", "Conceptos, diagnóstico OCDE, modelos y extensionismo territorial en México.", pasos)

def ruta_operacion_y_evaluacion_del_extensionismo_en_mexico():
    """Ruta de lectura: 5. Operación y evaluación del extensionismo en México. CECS, UTE/UTEP y evaluaciones estatales del componente de extensionismo."""
    pasos = [doc_sagarpa_cecs(1), doc_sagarpa2012_ute(1), doc_sagarpa2012_utep(1), doc_sagarpa2014_eval(1), doc_sagarpa2017_chis(1), doc_sagarpa2017_mex(1), doc_inca2021_pi(1)]
    return _nodo("ruta", "r:5", "5. Operación y evaluación del extensionismo en México", "CECS, UTE/UTEP y evaluaciones estatales del componente de extensionismo.", pasos)

def ruta_pesa_y_seguridad_alimentaria():
    """Ruta de lectura: 6. PESA y seguridad alimentaria. Metodología PESA, ADR, promoción comunitaria y evaluación."""
    pasos = [doc_fao2015_pesamet(1), doc_fao2014_dip1(1), doc_fao2014_dip4(1), doc_fao2014_pesaexp(1), doc_ager2020_adr(1), doc_coneval2015_pesa(1), doc_tlax2016_pesa(1), doc_ea2017_pesa(1), doc_fao2012_elcsa(1)]
    return _nodo("ruta", "r:6", "6. PESA y seguridad alimentaria", "Metodología PESA, ADR, promoción comunitaria y evaluación.", pasos)

def ruta_escuelas_de_campo_y_metodologias_de_extension():
    """Ruta de lectura: 7. Escuelas de campo y metodologías de extensión. ECA y extensión participativa en distintos sistemas productivos."""
    pasos = [doc_fao2009_eca(1), doc_fao2011_eca(1), doc_fao2015_ecasilvo(1), doc_fao2022_ecasan(1), doc_iica2013_cafe(1)]
    return _nodo("ruta", "r:7", "7. Escuelas de campo y metodologías de extensión", "ECA y extensión participativa en distintos sistemas productivos.", pasos)

def ruta_politica_vigente_y_futuro_2020_2026():
    """Ruta de lectura: 8. Política vigente y futuro (2020-2026). Producción para el Bienestar, programa sectorial y extensión digital."""
    pasos = [doc_coneval2022_ppb(1), doc_sader2026_rop(1), doc_sader2026_ps(1), doc_iica2021_ater40(1), doc_iica2026_digital(1)]
    return _nodo("ruta", "r:8", "8. Política vigente y futuro (2020-2026)", "Producción para el Bienestar, programa sectorial y extensión digital.", pasos)

INDICE = {
    "eje:fundamentos": eje_fundamentos,
    "eje:politico_institucional": eje_politico_institucional,
    "eje:economica": eje_economica,
    "eje:social": eje_social,
    "eje:ambiental": eje_ambiental,
    "eje:capacidades": eje_capacidades,
    "eje:gestion": eje_gestion,
    "eje:politicas": eje_politicas,
    "c:enfoque_territorial": concepto_enfoque_territorial,
    "c:territorio": concepto_territorio,
    "c:multidimensionalidad": concepto_multidimensionalidad,
    "c:cohesion_territorial": concepto_cohesion_territorial,
    "c:rural_urbano": concepto_rural_urbano,
    "c:identidad_territorial": concepto_identidad_territorial,
    "c:capitales_territoriales": concepto_capitales_territoriales,
    "c:desarrollo_sostenible": concepto_desarrollo_sostenible,
    "c:gobernanza": concepto_gobernanza,
    "c:institucionalidad": concepto_institucionalidad,
    "c:participacion": concepto_participacion,
    "c:concertacion": concepto_concertacion,
    "c:consejos_drs": concepto_consejos_drs,
    "c:capital_social": concepto_capital_social,
    "c:descentralizacion": concepto_descentralizacion,
    "c:municipio": concepto_municipio,
    "c:organizacion_productores": concepto_organizacion_productores,
    "c:actores_territoriales": concepto_actores_territoriales,
    "c:agricultura_familiar": concepto_agricultura_familiar,
    "c:pequenos_productores": concepto_pequenos_productores,
    "c:cadenas_valor": concepto_cadenas_valor,
    "c:mercados": concepto_mercados,
    "c:transformacion_productiva": concepto_transformacion_productiva,
    "c:empleo_no_agricola": concepto_empleo_no_agricola,
    "c:proyectos_productivos": concepto_proyectos_productivos,
    "c:financiamiento": concepto_financiamiento,
    "c:cafe": concepto_cafe,
    "c:ganaderia": concepto_ganaderia,
    "c:seguridad_alimentaria": concepto_seguridad_alimentaria,
    "c:nutricion": concepto_nutricion,
    "c:pobreza": concepto_pobreza,
    "c:elcsa": concepto_elcsa,
    "c:traspatio": concepto_traspatio,
    "c:genero": concepto_genero,
    "c:juventud": concepto_juventud,
    "c:pueblos_indigenas": concepto_pueblos_indigenas,
    "c:recursos_naturales": concepto_recursos_naturales,
    "c:agua_suelo": concepto_agua_suelo,
    "c:forestal": concepto_forestal,
    "c:cambio_climatico": concepto_cambio_climatico,
    "c:agroecologia": concepto_agroecologia,
    "c:extensionismo": concepto_extensionismo,
    "c:asistencia_tecnica": concepto_asistencia_tecnica,
    "c:desarrollo_capacidades": concepto_desarrollo_capacidades,
    "c:innovacion": concepto_innovacion,
    "c:transferencia_tecnologia": concepto_transferencia_tecnologia,
    "c:escuelas_campo": concepto_escuelas_campo,
    "c:productor_a_productor": concepto_productor_a_productor,
    "c:gestion_conocimiento": concepto_gestion_conocimiento,
    "c:extension_digital": concepto_extension_digital,
    "c:cecs": concepto_cecs,
    "c:extensionistas": concepto_extensionistas,
    "c:ciclo_gestion": concepto_ciclo_gestion,
    "c:diagnostico_participativo": concepto_diagnostico_participativo,
    "c:planeacion_participativa": concepto_planeacion_participativa,
    "c:plan_territorial": concepto_plan_territorial,
    "c:facilitacion": concepto_facilitacion,
    "c:promocion_comunitaria": concepto_promocion_comunitaria,
    "c:monitoreo_evaluacion": concepto_monitoreo_evaluacion,
    "c:indicadores": concepto_indicadores,
    "c:sistematizacion": concepto_sistematizacion,
    "c:focalizacion": concepto_focalizacion,
    "c:ldrs": concepto_ldrs,
    "c:pec": concepto_pec,
    "c:pesa": concepto_pesa,
    "c:adr": concepto_adr,
    "c:produccion_bienestar": concepto_produccion_bienestar,
    "c:estrategia_desarrollo_territorial": concepto_estrategia_desarrollo_territorial,
    "c:red_gtd": concepto_red_gtd,
    "c:componente_extensionismo": concepto_componente_extensionismo,
    "c:ute": concepto_ute,
    "c:reglas_operacion": concepto_reglas_operacion,
    "c:politica_publica": concepto_politica_publica,
    "c:siget": concepto_siget,
    "c:dtpn": concepto_dtpn,
    "d:IICA2021-ATER40": doc_iica2021_ater40,
    "d:IICA2013-CAFE": doc_iica2013_cafe,
    "d:IICA2017-DVE": doc_iica2017_dve,
    "d:IICA2018-OFDEM": doc_iica2018_ofdem,
    "d:IICA-RAR": doc_iica_rar,
    "d:IICA2017-EXTTER": doc_iica2017_extter,
    "d:IICA2012-EXTGT": doc_iica2012_extgt,
    "d:FAO2016-ATERP": doc_fao2016_aterp,
    "d:FAO2016-SUR": doc_fao2016_sur,
    "d:CH2022-FOREST": doc_ch2022_forest,
    "d:IICA2026-DIGITAL": doc_iica2026_digital,
    "d:INCA2021-PI": doc_inca2021_pi,
    "d:OCDE2011-EXT": doc_ocde2011_ext,
    "d:RIMISP2018-MOD": doc_rimisp2018_mod,
    "d:SAGARPA-CECS": doc_sagarpa_cecs,
    "d:IICA2010-EXTSAN": doc_iica2010_extsan,
    "d:AGER2020-ADR": doc_ager2020_adr,
    "d:IICA2013-CASOS": doc_iica2013_casos,
    "d:CAN2012-MOD": doc_can2012_mod,
    "d:CIDES2009-ENF": doc_cides2009_enf,
    "d:FAO2007-DTR": doc_fao2007_dtr,
    "d:FAO2015-IR": doc_fao2015_ir,
    "d:FAO2016-COM": doc_fao2016_com,
    "d:FAO2019-DTR": doc_fao2019_dtr,
    "d:FAO2020-CALDONO": doc_fao2020_caldono,
    "d:IICA2008-SEPUL": doc_iica2008_sepul,
    "d:GYPP2015-EDTR": doc_gypp2015_edtr,
    "d:GYPP2018-REDGTD": doc_gypp2018_redgtd,
    "d:IICA2011-EDT": doc_iica2011_edt,
    "d:IICA2003-SINOP": doc_iica2003_sinop,
    "d:IICA2003-ET": doc_iica2003_et,
    "d:IICA2005-MX": doc_iica2005_mx,
    "d:IICA2006-PROSP": doc_iica2006_prosp,
    "d:RIMISP2004-DTR": doc_rimisp2004_dtr,
    "d:RIMISP2009-CAT": doc_rimisp2009_cat,
    "d:FAO2015-PESAMET": doc_fao2015_pesamet,
    "d:FAO2005-DTPN": doc_fao2005_dtpn,
    "d:FAO2009-ECA": doc_fao2009_eca,
    "d:FAO2011-ECA": doc_fao2011_eca,
    "d:FAO2013-DTPN": doc_fao2013_dtpn,
    "d:FAO2013-ETP": doc_fao2013_etp,
    "d:FAO2015-ECASILVO": doc_fao2015_ecasilvo,
    "d:FAO2022-ECASAN": doc_fao2022_ecasan,
    "d:IICA2017-SIGET4": doc_iica2017_siget4,
    "d:IICA2017-SIGET5": doc_iica2017_siget5,
    "d:IICA2016-SIGET1": doc_iica2016_siget1,
    "d:SAGARPA2012-UTEP": doc_sagarpa2012_utep,
    "d:SAGARPA2012-UTE": doc_sagarpa2012_ute,
    "d:CONEVAL2022-PPB": doc_coneval2022_ppb,
    "d:FAO2013-POB": doc_fao2013_pob,
    "d:SADER2026-PS": doc_sader2026_ps,
    "d:SADER2026-ROP": doc_sader2026_rop,
    "d:SAGARPA2014-EVAL": doc_sagarpa2014_eval,
    "d:SAGARPA2017-CHIS": doc_sagarpa2017_chis,
    "d:SAGARPA2017-MEX": doc_sagarpa2017_mex,
    "d:CONEVAL2015-PESA": doc_coneval2015_pesa,
    "d:EA2017-PESA": doc_ea2017_pesa,
    "d:FAO2004-SIST": doc_fao2004_sist,
    "d:FAO2008-DRP": doc_fao2008_drp,
    "d:FAO2012-ELCSA": doc_fao2012_elcsa,
    "d:FAO2012-SANMUN": doc_fao2012_sanmun,
    "d:FAO2012-HUANACO": doc_fao2012_huanaco,
    "d:FAO2013-PANSAN": doc_fao2013_pansan,
    "d:FAO2014-DIP1": doc_fao2014_dip1,
    "d:FAO2014-DIP2": doc_fao2014_dip2,
    "d:FAO2014-DIP3": doc_fao2014_dip3,
    "d:FAO2014-DIP4": doc_fao2014_dip4,
    "d:FAO2014-DIP5": doc_fao2014_dip5,
    "d:FAO2014-DIP6": doc_fao2014_dip6,
    "d:FAO2014-PESAEXP": doc_fao2014_pesaexp,
    "d:FAO2017-PESA15": doc_fao2017_pesa15,
    "d:FAO2022-MUNSAN": doc_fao2022_munsan,
    "d:OAX2008-PMDRS": doc_oax2008_pmdrs,
    "d:TLAX2016-PESA": doc_tlax2016_pesa,
    "i:iica": institucion_iica,
    "i:inca_rural": institucion_inca_rural,
    "i:red_gtd": institucion_red_gtd,
    "i:fao": institucion_fao,
    "i:bid": institucion_bid,
    "i:chapingo_ciestaam": institucion_chapingo_ciestaam,
    "i:ocde": institucion_ocde,
    "i:sagarpa": institucion_sagarpa,
    "i:rimisp": institucion_rimisp,
    "i:revista_ager": institucion_revista_ager,
    "i:comunidad_andina": institucion_comunidad_andina,
    "i:cides_umsa": institucion_cides_umsa,
    "i:gestion_y_politica_publica_cide": institucion_gestion_y_politica_publica_cide,
    "i:fida": institucion_fida,
    "i:fao_pesa_nicaragua": institucion_fao_pesa_nicaragua,
    "i:inifap": institucion_inifap,
    "i:coneval": institucion_coneval,
    "i:chapingo": institucion_chapingo,
    "i:sader": institucion_sader,
    "i:economia_actual_uaemex": institucion_economia_actual_uaemex,
    "i:fao_pesa_centroamerica": institucion_fao_pesa_centroamerica,
    "i:insfop": institucion_insfop,
    "i:municipio_de_san_francisco_ozolotepec": institucion_municipio_de_san_francisco_ozolotepec,
    "i:el_colegio_de_tlaxcala": institucion_el_colegio_de_tlaxcala,
    "i:gobierno_de_tlaxcala": institucion_gobierno_de_tlaxcala,
    "r:1": ruta_fundamentos_del_dtr_empieza_aqui,
    "r:2": ruta_dtr_aplicado_a_mexico,
    "r:3": ruta_gestion_territorial_paso_a_paso_metodos,
    "r:4": ruta_extensionismo_de_la_transferencia_a_la_gestion_territorial,
    "r:5": ruta_operacion_y_evaluacion_del_extensionismo_en_mexico,
    "r:6": ruta_pesa_y_seguridad_alimentaria,
    "r:7": ruta_escuelas_de_campo_y_metodologias_de_extension,
    "r:8": ruta_politica_vigente_y_futuro_2020_2026,
}
