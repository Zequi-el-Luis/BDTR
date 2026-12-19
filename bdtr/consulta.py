# -*- coding: utf-8 -*-
"""Consulta el grafo de conocimiento DTR desde la terminal o desde el chat.

Solo usa la biblioteca estándar de Python (funciona en Windows, Mac, Linux y en
las sesiones de Claude). Ejecuta desde la raíz del repositorio:

    python bdtr/consulta.py resumen
    python bdtr/consulta.py buscar "agencias de desarrollo"
    python bdtr/consulta.py nodo c:adr                 # ficha + vecinos (id o nombre)
    python bdtr/consulta.py nodo "enfoque territorial"
    python bdtr/consulta.py docs --concepto pesa       # documentos que tratan un concepto
    python bdtr/consulta.py docs --inst IICA --desde 2010
    python bdtr/consulta.py camino c:extensionismo c:consejos_drs
    python bdtr/consulta.py ruta 3                     # rutas de lectura (sin número: todas)
    python bdtr/consulta.py pasajes "consejo municipal" --doc IICA2005-MX -n 5
    python bdtr/consulta.py json c:pesa                # salida JSON para otros programas

Ids: d:<clave del catálogo>, c:<concepto>, eje:<eje>, i:<institución>, l:<lugar>, r:<n>.
"""
import argparse, collections, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _primero(*rutas):
    return next((r for r in rutas if os.path.exists(r)), rutas[0])


# funciona desde el repositorio (raíz/bdtr) y desde la carpeta del proyecto (DTR_grafo/bdtr)
GRAPH = _primero(os.path.join(ROOT, "DTR_grafo", "graph.json"), os.path.join(ROOT, "graph.json"))
TEXTOS = _primero(os.path.join(ROOT, "DTR_textos"), os.path.join(os.path.dirname(ROOT), "DTR_textos"))

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s or "").lower()) if unicodedata.category(c) != "Mn")


class Grafo:
    def __init__(self, path=GRAPH):
        data = json.load(open(path, encoding="utf-8"))
        self.meta = data.get("graph", {})
        self.nodes = {n["id"]: n for n in data["nodes"]}
        self.adj = collections.defaultdict(list)
        for l in data["links"]:
            self.adj[l["source"]].append((l["target"], l))
            self.adj[l["target"]].append((l["source"], l))

    # ---- búsqueda
    def buscar(self, texto, tipo=None, limite=20):
        terms = norm(texto).split()
        out = []
        for n in self.nodes.values():
            if tipo and n["type"] != tipo:
                continue
            hay = norm(" ".join(str(n.get(k, "")) for k in ("label", "clave", "autores", "institucion", "description", "eje_label"))
                       + " " + " ".join(n.get("keywords", [])))
            if all(t in hay for t in terms):
                score = (3 if norm(texto) in norm(n["label"]) else 0) + (1 if n["type"] == "concepto" else 0) + n.get("pagerank", 0) * 50
                out.append((score, n))
        return [n for _, n in sorted(out, key=lambda x: -x[0])[:limite]]

    def resolver(self, ref):
        if ref in self.nodes:
            return self.nodes[ref]
        for pre in ("d:", "c:", "eje:", "i:", "l:", "r:"):
            if pre + ref in self.nodes:
                return self.nodes[pre + ref]
        hits = self.buscar(ref, limite=1)
        return hits[0] if hits else None

    def vecinos(self, nid, relacion=None):
        out = []
        for m, l in self.adj[nid]:
            if relacion and l["relation"] != relacion:
                continue
            out.append((self.nodes[m], l))
        return sorted(out, key=lambda x: (x[1]["relation"], -(x[1].get("weight") or 0)))

    def camino(self, a, b, sin_similitud=False):
        prev, cola = {a: None}, [a]
        while cola:
            u = cola.pop(0)
            if u == b:
                break
            for v, l in self.adj[u]:
                if sin_similitud and l["relation"] == "similar_a":
                    continue
                if v not in prev:
                    prev[v] = (u, l)
                    cola.append(v)
        if b not in prev:
            return None
        path, u = [], b
        while prev[u] is not None:
            p, l = prev[u]
            path.append((p, l["relation"], u))
            u = p
        return list(reversed(path))

    def docs(self, concepto=None, inst=None, desde=None, carpeta=None, tipo=None):
        ds = [n for n in self.nodes.values() if n["type"] == "documento"]
        if concepto:
            c = self.resolver(concepto)
            peso = {m["id"]: l.get("weight", 0) for m, l in self.vecinos(c["id"], "trata")}
            ds = sorted([d for d in ds if d["id"] in peso], key=lambda d: -peso[d["id"]])
        if inst:
            ds = [d for d in ds if norm(inst) in norm(d.get("institucion"))]
        if desde:
            ds = [d for d in ds if d.get("anio") and int(d["anio"]) >= int(desde)]
        if carpeta:
            ds = [d for d in ds if norm(carpeta) in norm(d.get("folder"))]
        if tipo:
            ds = [d for d in ds if norm(tipo) in norm(d.get("tipo_doc"))]
        return ds


def pasajes(texto, doc=None, n=5, ancho=350, g=None):
    """Busca un texto literal (sin acentos ni mayúsculas) en los textos completos."""
    rx = re.compile(re.escape(norm(texto)).replace(r"\ ", r"\s+"))
    res = []
    for folder in sorted(os.listdir(TEXTOS)):
        d = os.path.join(TEXTOS, folder)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".txt"):
                continue
            clave = None
            if g:
                for x in g.nodes.values():
                    if x["type"] == "documento" and x["folder"] == folder and x["archivo"] == fn[:-4]:
                        clave = x["clave"]
            if doc and doc not in (clave, fn[:-4]):
                continue
            raw = open(os.path.join(d, fn), encoding="utf-8", errors="ignore").read()
            low = "".join(unicodedata.normalize("NFD", c)[0] for c in raw.lower())
            for m in rx.finditer(low):
                a, b = max(0, m.start() - ancho // 2), min(len(raw), m.end() + ancho // 2)
                res.append((clave or fn[:-4], re.sub(r"\s+", " ", raw[a:b]).strip()))
                if len([r for r in res if r[0] == (clave or fn[:-4])]) >= n:
                    break
    return res


def ficha(g, n, max_vecinos=25):
    L = [f"# {n['label']}  [{n['id']}]", f"Tipo: {n['type']}"]
    if n["type"] == "documento":
        L.append(f"{n.get('institucion')} · {n.get('anio') or 's/f'} · {n.get('autores') or ''}".strip(" ·"))
        L.append(f"{n.get('tipo_doc')} · {n.get('escala')} · {n.get('pais')} · carpeta {n.get('folder')}")
        L.append(f"Texto: DTR_textos/{n.get('folder')}/{n.get('archivo')}.txt")
        if n.get("keywords"):
            L.append("Palabras clave: " + ", ".join(n["keywords"]))
    if n["type"] == "concepto":
        L.append(f"Eje: {n.get('eje_label')} · documentos con ≥3 menciones: {n.get('df')}")
    if n.get("community_label"):
        L.append(f"Comunidad temática: {n['community_label']}")
    if n.get("description"):
        L.append("> " + n["description"])
    grupos = collections.defaultdict(list)
    for m, l in g.vecinos(n["id"]):
        grupos[l["relation"]].append((m, l))
    for rel, items in grupos.items():
        L.append(f"\n## {rel.replace('_', ' ')} ({len(items)})")
        for m, l in items[:max_vecinos]:
            extra = []
            if l.get("mentions"):
                extra.append(f"{l['mentions']} menc.")
            if rel == "similar_a":
                extra.append(f"sim {l['weight']}")
            if l.get("direction"):
                extra.append("→" if l["direction"].startswith(n["id"] + ">") else "←")
            if l.get("paso"):
                extra.append(f"paso {l['paso']}")
            anio = f" ({m.get('anio')})" if m.get("anio") else ""
            L.append(f"- {m['label']}{anio} [{m['id']}] {' '.join(extra)}")
            if l.get("evidence") and len(items) <= 15:
                L.append(f"    «{l['evidence'][:240]}»")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Consulta el grafo DTR (BDTR)")
    sp = ap.add_subparsers(dest="cmd")
    sp.add_parser("resumen")
    b = sp.add_parser("buscar"); b.add_argument("texto"); b.add_argument("--tipo"); b.add_argument("-n", type=int, default=20)
    f = sp.add_parser("nodo"); f.add_argument("ref"); f.add_argument("-n", type=int, default=25)
    j = sp.add_parser("json"); j.add_argument("ref")
    d = sp.add_parser("docs"); d.add_argument("--concepto"); d.add_argument("--inst"); d.add_argument("--desde"); d.add_argument("--carpeta"); d.add_argument("--tipo")
    c = sp.add_parser("camino"); c.add_argument("a"); c.add_argument("b"); c.add_argument("--sin-similitud", action="store_true")
    r = sp.add_parser("ruta"); r.add_argument("n", nargs="?")
    p = sp.add_parser("pasajes"); p.add_argument("texto"); p.add_argument("--doc"); p.add_argument("-n", type=int, default=5)
    a = ap.parse_args(argv)
    g = Grafo()

    if a.cmd in (None, "resumen"):
        cnt = collections.Counter(n["type"] for n in g.nodes.values())
        print(f"{g.meta.get('name')} · v{g.meta.get('version')} · {g.meta.get('generado')}")
        print(", ".join(f"{v} {k}" for k, v in cnt.items()))
        print("\nComunidades temáticas:")
        for k, v in g.meta.get("comunidades", {}).items():
            print(f"  {int(k)+1}. {v}")
        print("\nEjes:")
        for n in g.nodes.values():
            if n["type"] == "eje":
                print(f"  [{n['id']}] {n['label']}")
        print("\nRutas de lectura:")
        for n in g.nodes.values():
            if n["type"] == "ruta":
                print(f"  [{n['id']}] {n['label']}")
    elif a.cmd == "buscar":
        for n in g.buscar(a.texto, a.tipo, a.n):
            extra = f" — {n.get('institucion')} {n.get('anio')}" if n["type"] == "documento" else ""
            print(f"[{n['id']}] ({n['type']}) {n['label']}{extra}")
    elif a.cmd == "nodo":
        n = g.resolver(a.ref)
        print(ficha(g, n, a.n) if n else "No encontrado")
    elif a.cmd == "json":
        n = g.resolver(a.ref)
        out = dict(n, vecinos=[dict(id=m["id"], label=m["label"], **{k: v for k, v in l.items() if k not in ("source", "target")})
                                for m, l in g.vecinos(n["id"])])
        print(json.dumps(out, ensure_ascii=False, indent=1))
    elif a.cmd == "docs":
        for n in g.docs(a.concepto, a.inst, a.desde, a.carpeta, a.tipo):
            print(f"[{n['id']}] {n.get('anio') or 's/f'} · {n['label']} — {n.get('institucion')}")
    elif a.cmd == "camino":
        A, B = g.resolver(a.a), g.resolver(a.b)
        path = g.camino(A["id"], B["id"], a.sin_similitud)
        if not path:
            print("Sin camino")
        else:
            print(f"Camino de «{A['label']}» a «{B['label']}» ({len(path)} pasos):")
            for u, rel, v in path:
                print(f"  {g.nodes[u]['label']} —[{rel}]→ {g.nodes[v]['label']}")
    elif a.cmd == "ruta":
        for n in g.nodes.values():
            if n["type"] != "ruta" or (a.n and n["id"] not in (a.n, "r:" + str(a.n))):
                continue
            print(f"\n{n['label']}\n  {n['description']}")
            for i, c in enumerate(n.get("orden", [])):
                d = g.nodes.get("d:" + c)
                if d:
                    print(f"  {i+1}. {d['label']} ({d.get('institucion')} {d.get('anio')}) [d:{c}]")
    elif a.cmd == "pasajes":
        for clave, frag in pasajes(a.texto, a.doc, a.n, g=g):
            print(f"[{clave}] …{frag}…\n")


if __name__ == "__main__":
    main()
