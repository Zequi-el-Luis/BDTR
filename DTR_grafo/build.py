# -*- coding: utf-8 -*-
"""Construye el grafo de conocimiento DTR de la biblioteca BDTR (versión 2).

Uso (desde la raíz del repositorio):
    pip install networkx
    python DTR_grafo/build.py

Lee:   DTR_textos/<carpeta>/*.txt, DTR_grafo/catalogo.tsv, DTR_grafo/ontologia.py
Escribe:
    DTR_grafo/graph.json          grafo en formato node-link (networkx / Graphify / D3)
    DTR_grafo/GRAPH_REPORT.md     informe analítico del grafo
    DTR_grafo/grafo_DTR.html      navegador interactivo (un solo archivo, sin internet)
    wiki/                         páginas Markdown enlazadas (conceptos, documentos, ...)
    bdtr/mapa_dtr.py              espejo del grafo como código Python (para Graphify)
"""
import csv, json, math, os, re, sys, unicodedata, collections, datetime, urllib.parse
import networkx as nx
from networkx.algorithms import community as nxc

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from ontologia import EJES, CONCEPTOS, RELACIONES, LUGARES, CITAS, RUTAS  # noqa: E402

TEXTOS = os.path.join(ROOT, "DTR_textos")
REPO_URL = "https://github.com/Zequi-el-Luis/BDTR/blob/main/"

# ------------------------------------------------------------------ utilidades
def base_char(c):
    return unicodedata.normalize("NFD", c)[0]

def norm(s):
    """Minúsculas y sin acentos, conservando la longitud (índices alineados)."""
    return "".join(base_char(c) for c in s.lower())

def slug(s):
    s = norm(s)
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s[:60]

def url_texto(folder, name):
    return REPO_URL + urllib.parse.quote(f"DTR_textos/{folder}/{name}.txt")

STOP = set("""a al algo algun alguna algunas alguno algunos ante antes aquel aquella aquellas aquellos aqui asi aun bajo
bien cada casi como con contra cual cuales cuando cuanto de del desde donde dos el ella ellas ello ellos en entre era
eran es esa esas ese eso esos esta estan estas este esto estos fue fueron ha han hasta hay la las le les lo los mas me
mi mientras mismo mucho muy nada ni no nos nuestra nuestro o otra otras otro otros para pero poco por porque que quien
se sea segun ser si sido sin sino sobre son su sus tal tambien tanto te tiene tienen todo todos tras tu un una unas uno
unos y ya cual cuales dicho dicha dichos dichas debe deben puede pueden parte partir manera forma traves cuenta caso
casos ademas embargo tipo tipos medio mayor menor nivel niveles general mediante respecto ello cada vez veces gran
grandes nuevo nueva nuevos nuevas primer primera segundo tercer uso hacer hace sido siendo tener total junto pagina
paginas figura cuadro grafico anexo tabla fuente elaboracion propia http https www org pdf vol num
the and for with that this from""".split())

def tokens(t):
    return [w for w in re.findall(r"[a-z]{4,}", t) if w not in STOP]

# ------------------------------------------------------------------ catálogo
catalogo = {}
with open(os.path.join(HERE, "catalogo.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        catalogo[(r["carpeta"], r["archivo"])] = r

docs = []
for folder in sorted(os.listdir(TEXTOS)):
    d = os.path.join(TEXTOS, folder)
    if not os.path.isdir(d):
        continue
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".txt"):
            continue
        name = fn[:-4]
        raw = open(os.path.join(d, fn), encoding="utf-8", errors="ignore").read()
        meta = catalogo.get((folder, name))
        if meta is None:  # documento nuevo sin catalogar: metadatos mínimos
            m = re.match(r"([A-Za-z\-_]+?)_(\d{4})_(.*)", name)
            meta = dict(carpeta=folder, archivo=name, clave=slug(name)[:24].upper(),
                        titulo=(m.group(3) if m else name).replace("_", " "),
                        institucion=(m.group(1).replace("_", " ") if m else ""), anio=(m.group(2) if m else ""),
                        autores="", tipo="Sin clasificar", escala="", pais="", resumen="(sin catalogar)")
            print("AVISO: documento sin catalogar:", folder, name)
        raw_c = re.sub(r"[ \t]+", " ", raw)
        docs.append(dict(meta, raw=raw_c, txt=norm(raw_c), chars=len(raw_c)))

N = len(docs)
byclave = {d["clave"]: d for d in docs}
print(f"{N} documentos")

# ------------------------------------------------------------------ conceptos
CRX = {k: re.compile("|".join(v[2])) for k, v in CONCEPTOS.items()}
LRX = {k: re.compile("|".join(v)) for k, v in LUGARES.items()}

def evidencia(d, rx, maxc=3):
    """Mejor fragmento textual (≈300 caracteres) que menciona el concepto."""
    best, bestscore = "", -1e9
    for i, m in enumerate(rx.finditer(d["txt"])):
        if i >= 80:
            break
        a, b = max(0, m.start() - 160), min(d["chars"], m.end() + 160)
        frag = d["raw"][a:b]
        letters = sum(ch.isalpha() for ch in frag)
        score = letters / max(1, len(frag)) - 0.02 * frag.count("..") - 0.01 * sum(ch.isdigit() for ch in frag)
        low = frag.lower()
        upper = sum(ch.isupper() for ch in frag) / max(1, letters)
        func = sum(low.count(w) for w in (" que ", " es ", " se ", " para ", " con ", " como ", " los ", " las "))
        score += 0.04 * min(func, 8) - 1.2 * upper
        if any(w in low for w in ("siglas", "indice", "índice", "contenido", "directorio", "isbn", "copyright")):
            score -= 1.0
        score -= 0.002 * i  # preferir menciones tempranas a igualdad
        if score > bestscore:
            best, bestscore = frag, score
    best = re.sub(r"\s+", " ", best).strip()
    return ("…" + best + "…") if best else ""

for d in docs:
    d["counts"] = {k: len(rx.findall(d["txt"])) for k, rx in CRX.items()}
    d["lugares"] = {k: len(rx.findall(d["txt"])) for k, rx in LRX.items()}
    d["ok"] = d["chars"] >= 2000

dfreq = {k: sum(1 for d in docs if d["ok"] and d["counts"][k] >= 3) for k in CONCEPTOS}
NOK = sum(1 for d in docs if d["ok"])

def tfidf_concepto(d, k):
    c = d["counts"][k]
    if c < 3 or not d["ok"]:
        return 0.0
    tf = 1 + math.log(c / (d["chars"] / 100000) + 1)
    idf = math.log((NOK + 1) / (dfreq[k] + 1)) + 1
    return tf * idf

# ------------------------------------------------------------------ similitud léxica
print("calculando tf-idf léxico…")
dfw = collections.Counter()
tfs = {}
for d in docs:
    if not d["ok"]:
        continue
    toks = tokens(d["txt"])
    tf = collections.Counter(toks)
    big = collections.Counter(a + " " + b for a, b in zip(toks, toks[1:]))
    tf.update({k: v for k, v in big.items() if v >= 3})
    tfs[d["clave"]] = tf
    dfw.update(tf.keys())
vecs, keywords = {}, {}
for cl, tf in tfs.items():
    tot = sum(tf.values())
    sc = {}
    for w, c in tf.items():
        if dfw[w] > 0.6 * NOK or c < 2:
            continue
        sc[w] = (c / tot) * math.log(NOK / dfw[w])
    top = dict(sorted(sc.items(), key=lambda x: -x[1])[:500])
    n = math.sqrt(sum(x * x for x in top.values())) or 1
    vecs[cl] = {w: x / n for w, x in top.items()}
    kw = [w for w, _ in sorted(sc.items(), key=lambda x: -x[1]) if " " in w and dfw[w] <= max(3, 0.25 * NOK)]
    out = []
    for w in kw:
        if all(not (set(w.split()) & set(o.split())) for o in out):
            out.append(w)
        if len(out) == 8:
            break
    keywords[cl] = out

def cos(a, b):
    va, vb = vecs[a], vecs[b]
    if len(va) > len(vb):
        va, vb = vb, va
    return sum(x * vb.get(w, 0) for w, x in va.items())

sims = {}
claves_ok = list(vecs)
for a in claves_ok:
    best = sorted(((cos(a, b), b) for b in claves_ok if b != a), reverse=True)[:4]
    for s, b in best:
        if s >= 0.12:
            key = tuple(sorted((a, b)))
            sims[key] = max(sims.get(key, 0), round(s, 3))

# ------------------------------------------------------------------ grafo
G = nx.Graph()
def add_edge(u, v, **a):
    G.add_edge(u, v, **a)

for k, (lab, desc) in EJES.items():
    G.add_node("eje:" + k, type="eje", label=lab, description=desc)
for k, (lab, eje, pats, defin) in CONCEPTOS.items():
    G.add_node("c:" + k, type="concepto", label=lab, eje=eje, eje_label=EJES[eje][0],
               description=defin, df=dfreq[k], sinonimos=[p.replace("\\b", "") for p in pats])
    add_edge("c:" + k, "eje:" + eje, relation="pertenece_a", confidence="CURATED", weight=1.0)
for a, rel, b in RELACIONES:
    assert a in CONCEPTOS and b in CONCEPTOS, (a, b)
    add_edge("c:" + a, "c:" + b, relation=rel, confidence="CURATED", weight=1.0, direction=f"c:{a}>c:{b}")

insts = collections.Counter()
for d in docs:
    did = "d:" + d["clave"]
    G.add_node(did, type="documento", label=d["titulo"], clave=d["clave"], folder=d["carpeta"],
               archivo=d["archivo"], institucion=d["institucion"], anio=d["anio"], autores=d["autores"],
               tipo_doc=d["tipo"], escala=d["escala"], pais=d["pais"], description=d["resumen"],
               chars=d["chars"], texto_ok=d["ok"], keywords=keywords.get(d["clave"], []),
               url=url_texto(d["carpeta"], d["archivo"]))
    for inst in [i.strip() for i in d["institucion"].split(";") if i.strip()]:
        iid = "i:" + slug(inst)
        if iid not in G:
            G.add_node(iid, type="institucion", label=inst)
        insts[iid] += 1
        add_edge(did, iid, relation="publicado_por", confidence="CURATED", weight=1.0)
    if not d["ok"]:
        continue
    sc = sorted(((tfidf_concepto(d, k), k) for k in CONCEPTOS), reverse=True)
    for s, k in [x for x in sc if x[0] > 0][:15]:
        add_edge(did, "c:" + k, relation="trata", confidence="EXTRACTED", weight=round(s, 3),
                 mentions=d["counts"][k], evidence=evidencia(d, CRX[k]))
    lug = sorted(((c / (d["chars"] / 100000), c, k) for k, c in d["lugares"].items() if c >= 5), reverse=True)[:4]
    for dens, c, k in lug:
        lid = "l:" + slug(k)
        if lid not in G:
            G.add_node(lid, type="lugar", label=k)
        add_edge(did, lid, relation="se_ubica_en", confidence="EXTRACTED", weight=round(min(1.0, dens / 50), 3), mentions=c)

for (a, b), s in sims.items():
    add_edge("d:" + a, "d:" + b, relation="similar_a", confidence="INFERRED", weight=s)

citas = []
for target, pat in CITAS.items():
    if target not in byclave:
        continue
    rx = re.compile(pat)
    ty = byclave[target]["anio"]
    for d in docs:
        if d["clave"] == target or not d["ok"]:
            continue
        if ty and d["anio"] and d["anio"] < ty:
            continue
        n = len(rx.findall(d["txt"]))
        if n >= 1:
            citas.append((d["clave"], target, n))
            G.add_edge("d:" + d["clave"], "d:" + target, relation="cita_o_dialoga_con", confidence="INFERRED",
                       weight=min(1.0, 0.3 + 0.1 * n), mentions=n, direction=f"d:{d['clave']}>d:{target}")

# rutas de lectura
for i, (ruta, (desc, claves)) in enumerate(RUTAS.items()):
    rid = "r:" + str(i + 1)
    G.add_node(rid, type="ruta", label=ruta, description=desc, orden=[c for c in claves if c in byclave])
    for j, c in enumerate(claves):
        if c in byclave:
            add_edge(rid, "d:" + c, relation="incluye_lectura", confidence="CURATED", weight=1.0, paso=j + 1)

# ------------------------------------------------------------------ comunidades y métricas
B = nx.Graph()
for u, v, a in G.edges(data=True):
    if a["relation"] in ("trata", "similar_a", "cita_o_dialoga_con"):
        B.add_edge(u, v, weight=a["weight"] if a["relation"] != "trata" else a["weight"] / 5)
comms = sorted(nxc.louvain_communities(B, weight="weight", seed=11, resolution=1.15), key=len, reverse=True)
cid = {}
for i, cs in enumerate(comms):
    for n in cs:
        cid[n] = i
pr = nx.pagerank(B, weight="weight") if B.number_of_nodes() else {}
btw = nx.betweenness_centrality(B, k=min(200, B.number_of_nodes()), seed=3) if B.number_of_nodes() else {}

def comm_name(i):
    cs = [n for n in comms[i] if n.startswith("c:")]
    cs.sort(key=lambda n: -pr.get(n, 0))
    return " · ".join(G.nodes[n]["label"] for n in cs[:3]) or f"Grupo {i+1}"
COMM_NAMES = {i: comm_name(i) for i in range(len(comms))}

for n in G.nodes:
    G.nodes[n]["community"] = cid.get(n, -1)
    G.nodes[n]["community_label"] = COMM_NAMES.get(cid.get(n, -1), "")
    G.nodes[n]["pagerank"] = round(pr.get(n, 0), 5)
    G.nodes[n]["degree"] = G.degree(n)

# posiciones del mapa (layout determinista, se guarda en el grafo)
# 1) núcleo: ejes, conceptos y documentos; 2) satélites (instituciones, lugares, rutas) junto a sus documentos
core = [n for n in G if n.split(":")[0] in ("eje", "c", "d")]
LG = nx.Graph()
LG.add_nodes_from(core)
for u, v, a in G.edges(data=True):
    if u in LG and v in LG:
        w = {"trata": 0.5 + min(a["weight"], 10) / 10, "pertenece_a": 3.0, "similar_a": 1.0, "cita_o_dialoga_con": 0.5}.get(a["relation"], 1.5)
        LG.add_edge(u, v, lw=w)
LG.remove_nodes_from([n for n in list(LG) if LG.degree(n) == 0])
pos = nx.spring_layout(LG, weight="lw", seed=7, iterations=400, k=2.2 / math.sqrt(max(1, LG.number_of_nodes())))
import random
rnd = random.Random(5)
for n in sorted(G, key=lambda n: n.startswith("d:")):  # documentos aislados al final, junto a su institución
    if n in pos:
        continue
    nb = [pos[m] for m in G[n] if m in pos]
    if nb:
        cx = sum(p[0] for p in nb) / len(nb); cy = sum(p[1] for p in nb) / len(nb)
    else:
        cx = cy = 0.0
    ang = rnd.random() * 6.283
    pos[n] = (cx + 0.06 * math.cos(ang), cy + 0.06 * math.sin(ang))
for n, (x, y) in pos.items():
    G.nodes[n]["x"] = round(float(x) * 1000, 1)
    G.nodes[n]["y"] = round(float(y) * 1000, 1)

# ------------------------------------------------------------------ graph.json
data = nx.node_link_data(G, edges="links") if "edges" in nx.node_link_data.__code__.co_varnames else nx.node_link_data(G)
data["graph"] = dict(
    name="BDTR · Grafo de conocimiento del Desarrollo Territorial Rural",
    version="2.0", generado=datetime.date.today().isoformat(),
    esquema=dict(
        tipos_nodo=dict(documento="d:<clave>", concepto="c:<clave>", eje="eje:<clave>", institucion="i:<slug>",
                        lugar="l:<slug>", ruta="r:<n>"),
        relaciones=sorted({a["relation"] for _, _, a in G.edges(data=True)}),
        confianza=dict(EXTRACTED="detectado en el texto (con evidencia)", CURATED="definido por la ontología o el catálogo",
                       INFERRED="calculado (similitud léxica o cita probable)")),
    comunidades=COMM_NAMES,
)
json.dump(data, open(os.path.join(HERE, "graph.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ informe
def L(n):
    return G.nodes[n]["label"]
docs_ok = [d for d in docs if d["ok"]]
R = []
R.append("# Informe del grafo de conocimiento DTR (v2)\n")
R.append(f"_Generado el {datetime.date.today().isoformat()} con `DTR_grafo/build.py`._\n")
R.append("## Resumen\n")
cnt = collections.Counter(G.nodes[n]["type"] for n in G)
rc = collections.Counter(a["relation"] for _, _, a in G.edges(data=True))
R.append(f"- **{cnt['documento']} documentos** ({N-len(docs_ok)} sin texto extraíble: requieren OCR), "
         f"**{cnt['concepto']} conceptos** en **{cnt['eje']} ejes**, {cnt['institucion']} instituciones, "
         f"{cnt['lugar']} lugares y {cnt['ruta']} rutas de lectura.")
main_rel = ("trata", "se_ubica_en", "publicado_por", "pertenece_a", "incluye_lectura", "cita_o_dialoga_con", "similar_a")
R.append(f"- {G.number_of_edges()} relaciones: " + ", ".join(f"{k} {rc[k]}" for k in main_rel) +
         f" y {sum(v for k, v in rc.items() if k not in main_rel)} relaciones conceptuales curadas ({len([k for k in rc if k not in main_rel])} tipos).")
R.append("- Confianza: EXTRACTED = detectado en el texto con evidencia citada; CURATED = ontología/catálogo experto; "
         "INFERRED = similitud léxica o cita probable.\n")

R.append("## Conceptos núcleo (PageRank en la red documento–concepto)\n")
cn = sorted([n for n in G if n.startswith("c:")], key=lambda n: -pr.get(n, 0))
R.append("| # | Concepto | Eje | Documentos que lo tratan |\n|---|---|---|---|")
for i, n in enumerate(cn[:20]):
    nd = sum(1 for x in G[n] if x.startswith("d:"))
    R.append(f"| {i+1} | [{L(n)}](../wiki/conceptos/{n[2:]}.md) | {G.nodes[n]['eje_label']} | {nd} |")

R.append("\n## Documentos más centrales\n")
dn = sorted([n for n in G if n.startswith("d:")], key=lambda n: -pr.get(n, 0))
for n in dn[:12]:
    a = G.nodes[n]
    R.append(f"- [{a['label']}](../wiki/documentos/{a['clave']}.md) — {a['institucion']} {a['anio']}")

R.append("\n## Documentos puente (unen comunidades distintas)\n")
bridges = sorted([n for n in G if n.startswith("d:")], key=lambda n: -btw.get(n, 0))[:10]
for n in bridges:
    cs = {cid.get(x) for x in G[n] if x.startswith("c:")}
    R.append(f"- {L(n)} ({G.nodes[n]['clave']}): conecta {len(cs)} comunidades")

R.append("\n## Comunidades temáticas\n")
for i, cs in enumerate(comms):
    ds = sorted([n for n in cs if n.startswith("d:")], key=lambda n: -pr.get(n, 0))
    cc = sorted([n for n in cs if n.startswith("c:")], key=lambda n: -pr.get(n, 0))
    if not ds:
        continue
    R.append(f"### {i+1}. {COMM_NAMES[i]}\n")
    R.append("Conceptos: " + ", ".join(L(n) for n in cc) + "\n")
    for n in ds:
        R.append(f"- {L(n)} ({G.nodes[n]['clave']})")
    R.append("")

R.append("## Conexiones sorprendentes\n")
R.append("Pares de documentos muy parecidos que pertenecen a carpetas o instituciones distintas:\n")
sur = []
for (a, b), s in sims.items():
    da, db = byclave[a], byclave[b]
    if da["carpeta"] != db["carpeta"] and not (set(da["institucion"].split("; ")) & set(db["institucion"].split("; "))):
        sur.append((s, a, b))
for s, a, b in sorted(sur, reverse=True)[:10]:
    R.append(f"- {byclave[a]['titulo']} ↔ {byclave[b]['titulo']} (similitud {s})")

R.append("\n## Diálogos entre textos (citas probables)\n")
inc = collections.Counter(t for _, t, _ in citas)
for t, n in inc.most_common():
    R.append(f"- **{byclave[t]['titulo']}** es retomado por {n} documentos")

R.append("\n## Huecos de la biblioteca (conceptos con poca cobertura)\n")
for k in sorted(CONCEPTOS, key=lambda k: dfreq[k])[:12]:
    R.append(f"- {CONCEPTOS[k][0]}: {dfreq[k]} documentos con ≥3 menciones")
R.append("\nSugerencias del experto DTR para completar la biblioteca: textos recientes sobre **financiamiento rural**, "
         "**juventud y relevo generacional**, **circuitos cortos y mercados territoriales**, **cambio climático en territorios**, "
         "y la serie completa **SiGET (fascículos 2 y 3)** del IICA; además, aplicar OCR a los documentos escaneados.\n")

R.append("## Preguntas que el grafo responde bien\n")
for q in ["¿Qué textos definen el enfoque territorial y cómo evolucionó de 2003 a 2019?",
          "¿Cómo se conecta el extensionismo con la gestión territorial en México?",
          "¿Qué metodología siguen las ADR del PESA y cómo se evaluó?",
          "¿Qué instrumentos crea la LDRS para la planeación territorial?",
          "¿Qué método uso para un diagnóstico participativo y luego un plan territorial?",
          "¿Qué dice la política vigente (Producción para el Bienestar 2026) sobre acompañamiento técnico?"]:
    R.append(f"- {q}")
open(os.path.join(HERE, "GRAPH_REPORT.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")

# ------------------------------------------------------------------ wiki
W = os.path.join(ROOT, "wiki")
for sub in ("conceptos", "documentos", "instituciones", "ejes"):
    os.makedirs(os.path.join(W, sub), exist_ok=True)
    for f in os.listdir(os.path.join(W, sub)):
        os.remove(os.path.join(W, sub, f))

def dlink(n, up="../"):
    a = G.nodes[n]
    return f"[{a['label']}]({up}documentos/{a['clave']}.md) ({a['institucion']} {a['anio']})".replace(" )", ")")
def clink(n, up="../"):
    return f"[{L(n)}]({up}conceptos/{n[2:]}.md)"

for k, (lab, eje, pats, defin) in CONCEPTOS.items():
    n = "c:" + k
    P = [f"# {lab}\n", f"**Eje:** [{EJES[eje][0]}](../ejes/{eje}.md) · **Comunidad:** {G.nodes[n]['community_label']}\n",
         f"> {defin}\n", f"Términos detectados: `{'`, `'.join(G.nodes[n]['sinonimos'])}`\n"]
    out = [(a["relation"], v) for v in G[n] for a in [G[n][v]] if v.startswith("c:")]
    if out:
        P.append("## Relaciones con otros conceptos\n")
        for rel, v in sorted(out, key=lambda x: x[0]):
            dirn = G[n][v].get("direction", "")
            if dirn.startswith(n + ">"):
                P.append(f"- {lab} **{rel.replace('_', ' ')}** {clink(v)}")
            else:
                P.append(f"- {clink(v)} **{rel.replace('_', ' ')}** {lab}")
        P.append("")
    ds = sorted([v for v in G[n] if v.startswith("d:")], key=lambda v: -G[n][v]["weight"])
    P.append(f"## Documentos que lo tratan ({len(ds)})\n")
    for v in ds:
        e = G[n][v]
        P.append(f"### {dlink(v)}\n\n{e['mentions']} menciones · relevancia {e['weight']}\n\n> {e['evidence']}\n")
    open(os.path.join(W, "conceptos", k + ".md"), "w", encoding="utf-8").write("\n".join(P))

for d in docs:
    n = "d:" + d["clave"]
    a = G.nodes[n]
    P = [f"# {a['label']}\n",
         f"| Campo | Valor |\n|---|---|\n| Clave | `{d['clave']}` |\n| Institución | {d['institucion']} |\n| Año | {d['anio'] or 's/f'} |\n"
         f"| Autores | {d['autores'] or '—'} |\n| Tipo | {d['tipo']} |\n| Escala | {d['escala']} · {d['pais']} |\n"
         f"| Carpeta | {d['carpeta']} |\n| Comunidad temática | {a['community_label']} |\n"
         f"| Texto completo | [{d['archivo']}.txt]({a['url']}) |\n",
         f"> {d['resumen']}\n"]
    if a["keywords"]:
        P.append("**Palabras clave distintivas:** " + ", ".join(a["keywords"]) + "\n")
    if not d["ok"]:
        P.append("⚠️ Este documento no tiene texto extraíble (PDF escaneado). Aplica OCR para integrarlo al grafo.\n")
    cs = sorted([v for v in G[n] if v.startswith("c:")], key=lambda v: -G[n][v]["weight"])
    if cs:
        P.append("## Conceptos que trata\n")
        for v in cs:
            e = G[n][v]
            P.append(f"- {clink(v)} — {e['mentions']} menciones. Evidencia: _{e['evidence'][:260]}_")
        P.append("")
    rel = [(v, G[n][v]) for v in G[n] if v.startswith("d:")]
    if rel:
        P.append("## Documentos relacionados\n")
        for v, e in sorted(rel, key=lambda x: -x[1]["weight"]):
            if e["relation"] == "similar_a":
                tag = f"similar (similitud {e['weight']})"
            elif e.get("direction", "").startswith(n + ">"):
                tag = "este documento lo retoma"
            else:
                tag = "retoma a este documento"
            P.append(f"- {dlink(v)} — {tag}")
        P.append("")
    lugs = [L(v) for v in G[n] if v.startswith("l:")]
    if lugs:
        P.append("**Lugares mencionados:** " + ", ".join(lugs) + "\n")
    rts = [L(v) for v in G[n] if v.startswith("r:")]
    if rts:
        P.append("**Rutas de lectura:** " + ", ".join(rts) + " ([ver rutas](../rutas.md))\n")
    open(os.path.join(W, "documentos", d["clave"] + ".md"), "w", encoding="utf-8").write("\n".join(P))

for iid in insts:
    ds = sorted([v for v in G[iid] if v.startswith("d:")], key=lambda v: G.nodes[v]["anio"] or "0")
    P = [f"# {L(iid)}\n", f"{len(ds)} documentos en la biblioteca.\n"]
    for v in ds:
        P.append(f"- {G.nodes[v]['anio'] or 's/f'} · {dlink(v)}")
    open(os.path.join(W, "instituciones", iid[2:] + ".md"), "w", encoding="utf-8").write("\n".join(P) + "\n")

for k, (lab, desc) in EJES.items():
    cs = [c for c, v in CONCEPTOS.items() if v[1] == k]
    P = [f"# {lab}\n", f"> {desc}\n", "## Conceptos\n"]
    for c in sorted(cs, key=lambda c: -pr.get("c:" + c, 0)):
        nd = sum(1 for x in G["c:" + c] if x.startswith("d:"))
        P.append(f"- {clink('c:' + c)} — {CONCEPTOS[c][3]} ({nd} documentos)")
    open(os.path.join(W, "ejes", k + ".md"), "w", encoding="utf-8").write("\n".join(P) + "\n")

P = ["# Rutas de lectura DTR\n", "Recorridos curados para estudiar la biblioteca por objetivo.\n"]
for i, (ruta, (desc, claves)) in enumerate(RUTAS.items()):
    P.append(f"## {ruta}\n\n{desc}\n")
    for j, c in enumerate([c for c in claves if c in byclave]):
        P.append(f"{j+1}. {dlink('d:' + c, up='')} — {byclave[c]['resumen']}")
    P.append("")
open(os.path.join(W, "rutas.md"), "w", encoding="utf-8").write("\n".join(P))

P = ["# Wiki de la biblioteca DTR\n",
     "Índice navegable del grafo de conocimiento. Cada página enlaza a sus vecinos en el grafo.\n",
     "- [Rutas de lectura](rutas.md)", "- [Informe del grafo](../DTR_grafo/GRAPH_REPORT.md)", "",
     "## Ejes y conceptos\n"]
for k, (lab, desc) in EJES.items():
    cs = [c for c, v in CONCEPTOS.items() if v[1] == k]
    P.append(f"### [{lab}](ejes/{k}.md)\n")
    P.append(" · ".join(f"[{CONCEPTOS[c][0]}](conceptos/{c}.md)" for c in cs) + "\n")
P.append("## Documentos por carpeta\n")
for folder in sorted({d["carpeta"] for d in docs}):
    P.append(f"### {folder}\n")
    for d in sorted([d for d in docs if d["carpeta"] == folder], key=lambda d: d["anio"] or "0"):
        P.append(f"- {d['anio'] or 's/f'} · [{d['titulo']}](documentos/{d['clave']}.md) — {d['institucion']}")
    P.append("")
P.append("## Instituciones\n")
P.append(" · ".join(f"[{L(i)}](instituciones/{i[2:]}.md) ({c})" for i, c in insts.most_common()) + "\n")
open(os.path.join(W, "README.md"), "w", encoding="utf-8").write("\n".join(P))

# ------------------------------------------------------------------ navegador HTML
nav = dict(
    nodes=[dict(id=n, **{k: v for k, v in a.items() if k not in ("sinonimos",)}) for n, a in G.nodes(data=True)],
    links=[dict(source=u, target=v, **a) for u, v, a in G.edges(data=True)],
    ejes={k: v[0] for k, v in EJES.items()},
    comunidades=COMM_NAMES,
    generado=datetime.date.today().isoformat(),
)
tpl = open(os.path.join(HERE, "plantilla_navegador.html"), encoding="utf-8").read()
html = tpl.replace("/*__DATA__*/null", json.dumps(nav, ensure_ascii=False).replace("</", "<\\/"))
open(os.path.join(HERE, "grafo_DTR.html"), "w", encoding="utf-8").write(html)

# ------------------------------------------------------------------ espejo en código para Graphify
def ident(prefix, s):
    s = re.sub(r"[^a-z0-9]+", "_", norm(s)).strip("_")
    return f"{prefix}_{s}"
FN = {}
for k in EJES:
    FN["eje:" + k] = ident("eje", k)
for k in CONCEPTOS:
    FN["c:" + k] = ident("concepto", k)
for d in docs:
    FN["d:" + d["clave"]] = ident("doc", d["clave"])
for i in insts:
    FN[i] = ident("institucion", i[2:])
for n in G:
    if n.startswith("r:"):
        FN[n] = ident("ruta", L(n).split(".")[1] if "." in L(n) else L(n))

def pystr(s):
    return json.dumps(s, ensure_ascii=False)

C = ['# -*- coding: utf-8 -*-',
     '"""Mapa DTR: espejo del grafo de conocimiento BDTR como código Python.',
     '',
     'ARCHIVO GENERADO por DTR_grafo/build.py: no lo edites a mano.',
     '',
     'Cada nodo del grafo es una función y cada relación es una llamada, de modo que',
     'las herramientas de grafos de código (Graphify) pueden navegar la biblioteca:',
     '  - graphify_callers(concepto_X)   -> documentos y conceptos que apuntan a X',
     '  - graphify_node(doc_Y)            -> ficha del documento y sus conceptos',
     '  - graphify_impact(concepto_X)     -> todo lo que depende de X',
     'Llamar una función devuelve un dict con la ficha del nodo y sus vecinos directos.',
     '"""',
     '',
     'def _nodo(tipo, id, etiqueta, descripcion, vecinos=(), **extra):',
     '    """Ficha estándar de un nodo del grafo DTR."""',
     '    return dict(tipo=tipo, id=id, etiqueta=etiqueta, descripcion=descripcion, vecinos=list(vecinos), **extra)',
     '']

def calls(n, kinds, profundidad_guard=True):
    vs = [v for v in G[n] if v.split(":")[0] + ":" in kinds and v in FN]
    vs.sort(key=lambda v: -G[n][v].get("weight", 0))
    return vs

for k, (lab, desc) in EJES.items():
    n = "eje:" + k
    vs = [v for v in G[n] if v.startswith("c:")]
    C += [f'def {FN[n]}(profundidad=0):', f'    """Eje DTR: {lab}. {desc}"""',
          f'    vecinos = []',
          f'    if profundidad < 1:',
          f'        vecinos = [' + ", ".join(f'{FN[v]}(profundidad + 1)' for v in vs) + ']',
          f'    return _nodo("eje", {pystr(n)}, {pystr(lab)}, {pystr(desc)}, vecinos)', '']
for k, (lab, eje, pats, defin) in CONCEPTOS.items():
    n = "c:" + k
    rels = [v for v in G[n] if v.startswith("c:") and G[n][v].get("direction", "").startswith(n + ">")]
    ds = sorted([v for v in G[n] if v.startswith("d:")], key=lambda v: -G[n][v]["weight"])
    doclines = "\n".join(f"      - {G.nodes[v]['clave']}: {G.nodes[v]['label']}" for v in ds[:12])
    C += [f'def {FN[n]}(profundidad=0):',
          f'    """Concepto DTR: {lab}.', '', f'    {defin}', '', f'    Eje: {EJES[eje][0]}.',
          f'    Documentos principales:', doclines, '    """',
          '    vecinos = []', '    if profundidad < 1:',
          f'        vecinos = [{FN["eje:" + eje]}(profundidad + 1)' + "".join(f", {FN[v]}(profundidad + 1)" for v in rels) + ']',
          f'    return _nodo("concepto", {pystr(n)}, {pystr(lab)}, {pystr(defin)}, vecinos,',
          f'                 documentos={pystr([G.nodes[v]["clave"] for v in ds])})', '']
for d in docs:
    n = "d:" + d["clave"]
    cs = calls(n, ("c:",))
    rel = [v for v in G[n] if v.startswith("d:") and (G[n][v]["relation"] == "similar_a" or G[n][v].get("direction", "").startswith(n + ">"))]
    ins = [v for v in G[n] if v.startswith("i:")]
    C += [f'def {FN[n]}(profundidad=0):',
          f'    """Documento: {d["titulo"]} ({d["institucion"]}, {d["anio"] or "s/f"}).', '',
          f'    {d["resumen"]}', '', f'    Tipo: {d["tipo"]}. Escala: {d["escala"]} ({d["pais"]}).',
          f'    Texto: DTR_textos/{d["carpeta"]}/{d["archivo"]}.txt', '    """',
          '    vecinos = []', '    if profundidad < 1:',
          '        vecinos = [' + ", ".join(f'{FN[v]}(profundidad + 1)' for v in ins + cs + rel) + ']',
          f'    return _nodo("documento", {pystr(n)}, {pystr(d["titulo"])}, {pystr(d["resumen"])}, vecinos,',
          f'                 institucion={pystr(d["institucion"])}, anio={pystr(d["anio"])}, texto={pystr("DTR_textos/" + d["carpeta"] + "/" + d["archivo"] + ".txt")})', '']
for i in insts:
    C += [f'def {FN[i]}(profundidad=0):', f'    """Institución: {L(i)}."""',
          f'    return _nodo("institucion", {pystr(i)}, {pystr(L(i))}, "")', '']
for n in G:
    if n.startswith("r:"):
        a = G.nodes[n]
        C += [f'def {FN[n]}():', f'    """Ruta de lectura: {a["label"]}. {a["description"]}"""',
              '    pasos = [' + ", ".join(f'{FN["d:" + c]}(1)' for c in a["orden"]) + ']',
              f'    return _nodo("ruta", {pystr(n)}, {pystr(a["label"])}, {pystr(a["description"])}, pasos)', '']
C += ['INDICE = {', *[f'    {pystr(n)}: {FN[n]},' for n in FN], '}', '']
os.makedirs(os.path.join(ROOT, "bdtr"), exist_ok=True)
open(os.path.join(ROOT, "bdtr", "mapa_dtr.py"), "w", encoding="utf-8").write("\n".join(C))

# ------------------------------------------------------------------ README del repositorio
RM = [open(os.path.join(HERE, "README_cabecera.md"), encoding="utf-8").read()]
RM.append("## Mapa de conceptos por eje\n")
for k, (lab, desc) in EJES.items():
    RM.append(f"### {lab}\n\n_{desc}_\n")
    for c in sorted([c for c, v in CONCEPTOS.items() if v[1] == k], key=lambda c: -pr.get("c:" + c, 0)):
        n = "c:" + c
        ds = sorted([v for v in G[n] if v.startswith("d:")], key=lambda v: -G[n][v]["weight"])[:3]
        leer = "; ".join(f"[{G.nodes[v]['clave']}](wiki/documentos/{G.nodes[v]['clave']}.md)" for v in ds)
        RM.append(f"- **[{CONCEPTOS[c][0]}](wiki/conceptos/{c}.md)** (`{FN[n]}`) — {CONCEPTOS[c][3]}" + (f" Leer: {leer}" if leer else ""))
    RM.append("")
RM.append("## Rutas de lectura\n")
for n in [n for n in G if n.startswith("r:")]:
    a = G.nodes[n]
    RM.append(f"**{a['label']}** — {a['description']}\n")
    RM.append(" → ".join(f"[{byclave[c]['titulo']}](wiki/documentos/{c}.md) ({byclave[c]['anio'] or 's/f'})" for c in a["orden"]) + "\n")
RM.append("## Comunidades temáticas detectadas\n")
for i, nm in COMM_NAMES.items():
    ds = [x for x in comms[i] if x.startswith("d:")]
    RM.append(f"{i+1}. **{nm}** — {len(ds)} documentos")
RM.append("\n## Catálogo de documentos\n")
RM.append("| Clave | Año | Título | Institución | Tipo | Ámbito |\n|---|---|---|---|---|---|")
for d in sorted(docs, key=lambda d: (d["carpeta"], d["anio"] or "0")):
    RM.append(f"| [{d['clave']}](wiki/documentos/{d['clave']}.md) | {d['anio'] or 's/f'} | {d['titulo']} | {d['institucion']} | {d['tipo']} | {d['pais']} |")
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write("\n".join(RM) + "\n")

print(f"OK: {G.number_of_nodes()} nodos, {G.number_of_edges()} relaciones, {len(comms)} comunidades")
