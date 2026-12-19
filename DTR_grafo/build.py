import os, re, json, math, unicodedata, sys, collections
import networkx as nx
from networkx.algorithms import community as nxc

ROOT = sys.argv[1]
OUT = sys.argv[2]

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

# Concepto -> (grupo temático, [patrones regex sobre texto normalizado])
C = {
 "Extensionismo": ("Extensión y capacidades", [r"extensionis\w+", r"extension (rural|agricola|agropecuaria)"]),
 "Asistencia técnica": ("Extensión y capacidades", [r"asistencia tecnica"]),
 "Escuelas de campo": ("Extensión y capacidades", [r"escuelas? de campo", r"\beca\b"]),
 "Transferencia de tecnología": ("Extensión y capacidades", [r"transferencia de tecnologia"]),
 "Innovación": ("Extensión y capacidades", [r"innovacion(es)?"]),
 "Desarrollo de capacidades": ("Extensión y capacidades", [r"desarrollo de capacidades", r"fortalecimiento de capacidades"]),
 "Gestión del conocimiento": ("Extensión y capacidades", [r"gestion del conocimiento", r"redes? de conocimiento"]),
 "Extensión digital / TIC": ("Extensión y capacidades", [r"\btic\b", r"extension (rural )?digital", r"tecnologias de (la )?informacion"]),
 "Productor a productor": ("Extensión y capacidades", [r"(de )?campesino a campesino", r"productor a productor"]),
 "CECS / centros de extensión": ("Extensión y capacidades", [r"\bcecs?\b", r"centros? (estatales )?de capacitacion"]),
 "INCA Rural": ("Instituciones y programas", [r"inca rural"]),
 "Enfoque territorial": ("Territorio y gobernanza", [r"enfoque territorial", r"desarrollo territorial", r"\bdtr\b"]),
 "Gestión territorial": ("Territorio y gobernanza", [r"gestion (social )?(del |de los )?territori\w+", r"gestion territorial"]),
 "Gobernanza": ("Territorio y gobernanza", [r"gobernanza"]),
 "Participación": ("Territorio y gobernanza", [r"participacion (social|comunitaria|ciudadana)", r"participativ[oa]s?"]),
 "Concertación / negociación": ("Territorio y gobernanza", [r"concertacion", r"negociad[oa]", r"negociacion"]),
 "Consejos de desarrollo rural": ("Territorio y gobernanza", [r"consejos? (municipal|distrital|estatal)e?s? (para el |de )?desarrollo rural", r"\bcmdrs\b", r"\bcddrs\b"]),
 "Capital social": ("Territorio y gobernanza", [r"capital social"]),
 "Institucionalidad": ("Territorio y gobernanza", [r"institucionalidad", r"arreglos institucionales", r"transformacion institucional"]),
 "Transformación productiva": ("Territorio y gobernanza", [r"transformacion productiva"]),
 "Vínculos rural-urbanos": ("Territorio y gobernanza", [r"rural[- ]urban\w+", r"nueva ruralidad"]),
 "Identidad territorial": ("Territorio y gobernanza", [r"identidad territorial", r"identidad cultural"]),
 "Descentralización": ("Territorio y gobernanza", [r"descentraliza\w+"]),
 "Municipio": ("Territorio y gobernanza", [r"municipal(es)?", r"municipios?"]),
 "Planeación participativa": ("Planeación y métodos", [r"planeacion participativa", r"planificacion participativa", r"planeacion comunitaria", r"planificacion comunitaria"]),
 "Diagnóstico participativo": ("Planeación y métodos", [r"diagnostico (rural )?participativo", r"\bdrp\b", r"diagnostico comunitario"]),
 "Plan de desarrollo territorial": ("Planeación y métodos", [r"plan(es)? (municipal(es)? )?de desarrollo (rural|territorial|comunitario)", r"\bpmdrs\b", r"agenda territorial"]),
 "Sistematización": ("Planeación y métodos", [r"sistematizacion"]),
 "Facilitación": ("Planeación y métodos", [r"facilitador(es|a)?", r"facilitacion"]),
 "Promoción comunitaria": ("Planeación y métodos", [r"promotor(es|a)? comunitari\w+", r"promocion comunitaria"]),
 "Agencias de desarrollo rural (ADR)": ("Planeación y métodos", [r"agencias? de desarrollo rural", r"\badr\b"]),
 "Monitoreo y evaluación": ("Planeación y métodos", [r"monitoreo", r"seguimiento y evaluacion", r"evaluacion de (resultados|impacto|procesos)"]),
 "Indicadores": ("Planeación y métodos", [r"indicadores?"]),
 "Cadenas de valor": ("Economía y producción", [r"cadenas? (de valor|productivas?|agroalimentarias?)"]),
 "Agricultura familiar": ("Economía y producción", [r"agricultura familiar"]),
 "Pequeños productores": ("Economía y producción", [r"pequenos? productor\w*", r"productores? de pequena escala"]),
 "Mercados": ("Economía y producción", [r"acceso a mercados?", r"mercados? locales?", r"comercializacion"]),
 "Organización de productores": ("Economía y producción", [r"organizacion(es)? (de productores|economicas|campesinas)", r"cooperativas?"]),
 "Proyectos productivos": ("Economía y producción", [r"proyectos? productivos?"]),
 "Empleo rural no agrícola": ("Economía y producción", [r"(empleo|ingreso)s? rural(es)? no agricola", r"no agricola"]),
 "Café": ("Economía y producción", [r"\bcafe\b", r"cafeticultor\w*"]),
 "Ganadería / silvopastoril": ("Economía y producción", [r"silvopastori\w+", r"ganaderi\w+"]),
 "Seguridad alimentaria": ("Alimentación y bienestar", [r"seguridad alimentaria", r"\bsan\b", r"inseguridad alimentaria"]),
 "Nutrición": ("Alimentación y bienestar", [r"nutricion\w*", r"desnutricion"]),
 "Pobreza rural": ("Alimentación y bienestar", [r"pobreza( rural)?"]),
 "Escala ELCSA": ("Alimentación y bienestar", [r"\belcsa\b", r"escala latinoamericana"]),
 "Traspatio / hogar": ("Alimentación y bienestar", [r"traspatio", r"huertos? familiar\w*"]),
 "Género y mujeres": ("Alimentación y bienestar", [r"genero", r"mujeres"]),
 "Juventud rural": ("Alimentación y bienestar", [r"jovenes rurales", r"juventud"]),
 "Pueblos indígenas": ("Alimentación y bienestar", [r"indigenas?", r"pueblos originarios"]),
 "Sostenibilidad / recursos naturales": ("Ambiente", [r"sostenib\w+", r"sustentab\w+", r"recursos naturales"]),
 "Agua y suelo": ("Ambiente", [r"conservacion de suelos?", r"captacion de agua", r"manejo del agua", r"cosecha de agua"]),
 "Gestión forestal": ("Ambiente", [r"forestal(es)?", r"bosques?"]),
 "Cambio climático": ("Ambiente", [r"cambio climatico", r"resiliencia"]),
 "Agroecología": ("Ambiente", [r"agroecolog\w+"]),
 "PESA": ("Instituciones y programas", [r"\bpesa\b"]),
 "Producción para el Bienestar": ("Instituciones y programas", [r"produccion para el bienestar"]),
 "SAGARPA / SADER": ("Instituciones y programas", [r"\bsagarpa\b", r"\bsader\b"]),
 "FAO": ("Instituciones y programas", [r"\bfao\b"]),
 "IICA": ("Instituciones y programas", [r"\biica\b"]),
 "RIMISP": ("Instituciones y programas", [r"\brimisp\b"]),
 "CONEVAL": ("Instituciones y programas", [r"\bconeval\b"]),
 "Ley de Desarrollo Rural Sustentable": ("Instituciones y programas", [r"ley de desarrollo rural sustentable", r"\bldrs\b"]),
 "PEC (Programa Especial Concurrente)": ("Instituciones y programas", [r"programa especial concurrente", r"\bpec\b"]),
 "Reglas de operación": ("Instituciones y programas", [r"reglas de operacion"]),
 "Política pública": ("Instituciones y programas", [r"politicas? publicas?"]),
 "UTEP / UTE": ("Instituciones y programas", [r"\buteps?\b", r"unidad tecnica especializada"]),
 "Red GTD": ("Instituciones y programas", [r"red gtd", r"gestion territorial del desarrollo"]),
 "América Latina": ("Geografía", [r"america latina", r"\balc\b"]),
 "México": ("Geografía", [r"mexic\w+"]),
 "MERCOSUR / Sudamérica": ("Geografía", [r"mercosur", r"america del sur", r"brasil", r"argentina", r"uruguay", r"paraguay"]),
 "Oaxaca": ("Geografía", [r"oaxaca"]),
 "Chiapas": ("Geografía", [r"chiapas"]),
 "Tlaxcala": ("Geografía", [r"tlaxcala", r"huamantla"]),
 "Estado de México": ("Geografía", [r"estado de mexico", r"edomex"]),
 "Guerrero": ("Geografía", [r"guerrero"]),
 "Andes / Comunidad Andina": ("Geografía", [r"comunidad andina", r"andin\w+", r"bolivia", r"peru\b", r"ecuador", r"colombia"]),
 "Chile": ("Geografía", [r"\bchile\b", r"mapuche"]),
}
COMP = {k: (g, re.compile("|".join(p))) for k, (g, p) in C.items()}

index = {}
with open(os.path.join(ROOT, "INDICE.tsv"), encoding="utf-8") as f:
    next(f)
    for line in f:
        p = line.rstrip("\n").split("\t")
        if len(p) >= 5: index[(p[0], p[1])] = p

docs = []
for folder in sorted(os.listdir(ROOT)):
    d = os.path.join(ROOT, folder)
    if not os.path.isdir(d): continue
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".txt"): continue
        txt = norm(open(os.path.join(d, fn), encoding="utf-8", errors="ignore").read())
        name = fn[:-4]
        meta = index.get((folder, name), [folder, name, "", "", ""])
        counts = {k: len(rx.findall(txt)) for k, (g, rx) in COMP.items()}
        m = re.match(r"([A-Za-z\-_]+?)_(\d{4})_(.*)", name)
        label = (m.group(3).replace("_", " ") if m else name.replace("_", " ")).strip()
        docs.append(dict(id="d:" + folder + "/" + name, folder=folder, name=name, label=label,
                         org=m.group(1).replace("_", " ") if m else "", year=m.group(2) if m else "",
                         chars=len(txt), pages=meta[2], status=meta[4], counts=counts))

N = len(docs)
dfreq = {k: sum(1 for d in docs if d["counts"][k] >= 3) for k in C}
G = nx.Graph()
for k, (g, _) in C.items():
    G.add_node("c:" + k, kind="concept", label=k, group=g, df=dfreq[k])
for d in docs:
    G.add_node(d["id"], kind="doc", label=d["label"], folder=d["folder"], org=d["org"], year=d["year"],
               chars=d["chars"], pages=d["pages"], status=d["status"])
    if d["chars"] < 2000: continue
    scores = []
    for k, c in d["counts"].items():
        if c < 3: continue
        tf = c / (d["chars"] / 100000)            # menciones por 100k caracteres
        idf = math.log((N + 1) / (dfreq[k] + 1)) + 1
        scores.append((tf * idf, k, c))
    scores.sort(reverse=True)
    for s, k, c in scores[:12]:                  # 12 conceptos más característicos por documento
        G.add_edge(d["id"], "c:" + k, weight=round(s, 2), mentions=c, rel="trata")

# Similitud documento-documento (coseno sobre vectores tf-idf de conceptos)
def vec(d):
    v = {}
    for k, c in d["counts"].items():
        if c >= 3 and d["chars"] >= 2000:
            v[k] = (c / (d["chars"] / 100000)) * (math.log((N + 1) / (dfreq[k] + 1)) + 1)
    n = math.sqrt(sum(x * x for x in v.values())) or 1
    return {k: x / n for k, x in v.items()}
V = {d["id"]: vec(d) for d in docs}
sims = []
for i, a in enumerate(docs):
    best = []
    for b in docs:
        if a is b: continue
        s = sum(V[a["id"]].get(k, 0) * x for k, x in V[b["id"]].items())
        best.append((s, b["id"]))
    best.sort(reverse=True)
    for s, bid in best[:3]:
        if s > 0.55:
            sims.append((a["id"], bid, round(s, 3)))

# Comunidades sobre el grafo bipartito
comms = nxc.louvain_communities(G, weight="weight", seed=7, resolution=1.1)
cid = {}
for i, cset in enumerate(sorted(comms, key=len, reverse=True)):
    for n in cset: cid[n] = i
for n in G.nodes: G.nodes[n]["community"] = cid.get(n, -1)

deg = dict(G.degree())
nodes = [dict(id=n, degree=deg[n], **G.nodes[n]) for n in G.nodes]
links = [dict(source=u, target=v, **a) for u, v, a in G.edges(data=True)]
seen = set()
for a, b, s in sims:
    key = tuple(sorted((a, b)))
    if key in seen: continue
    seen.add(key)
    links.append(dict(source=a, target=b, weight=s, rel="similar"))
json.dump(dict(nodes=nodes, links=links), open(os.path.join(OUT, "graph.json"), "w", encoding="utf-8"), ensure_ascii=False)

# Informe
L = []
L.append("# Informe del grafo de conocimiento DTR\n")
L.append(f"- Documentos: {N} ({sum(1 for d in docs if d['chars']<2000)} con poco texto, probablemente escaneados, sin conexiones)")
L.append(f"- Conceptos: {len(C)}")
L.append(f"- Relaciones documento–concepto: {G.number_of_edges()}; relaciones de similitud documento–documento: {len(seen)}\n")
L.append("## Conceptos más centrales (número de documentos conectados)\n")
cdeg = sorted(((deg['c:'+k], k) for k in C), reverse=True)
for dg, k in cdeg[:20]: L.append(f"- **{k}**: {dg} documentos")
L.append("\n## Conceptos poco cubiertos (documentos con 3 o más menciones; posibles huecos)\n")
for k in sorted(C, key=lambda k: dfreq[k])[:12]: L.append(f"- {k}: {dfreq[k]} documentos")
L.append("\n## Comunidades temáticas\n")
for i, cset in enumerate(sorted(comms, key=len, reverse=True)):
    cs = sorted([G.nodes[n]["label"] for n in cset if n.startswith("c:")], key=lambda x: -deg["c:"+x])
    ds = sorted([n for n in cset if n.startswith("d:")], key=lambda n: -deg[n])
    if not ds: continue
    L.append(f"### Comunidad {i+1}: {', '.join(cs[:4])}\n")
    L.append(f"Conceptos: {', '.join(cs)}\n")
    L.append("Documentos:")
    for n in ds: L.append(f"- {G.nodes[n]['label']} ({G.nodes[n]['folder']})")
    L.append("")
L.append("## Documentos puente (conectan más comunidades distintas)\n")
br = []
for d in docs:
    cs = {cid[nb] for nb in G.neighbors(d["id"])}
    br.append((len(cs), d["label"], d["folder"]))
for n, l, f in sorted(br, reverse=True)[:10]: L.append(f"- {l} ({f}): {n} comunidades")
L.append("\n## Pares de documentos más parecidos\n")
for a, b, s in sorted(sims, key=lambda x: -x[2])[:15]:
    if a < b: L.append(f"- {G.nodes[a]['label']} ↔ {G.nodes[b]['label']} (similitud {s})")
open(os.path.join(OUT, "GRAPH_REPORT.md"), "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
