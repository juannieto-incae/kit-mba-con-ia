# -*- coding: utf-8 -*-
"""Genera el canvas de un caso en <bóveda>/04 Mapas con el formato de 3 columnas
(1 · Conceptos de la nota técnica → 2 · Evidencia del caso → 3 · Decisión) y lo valida.

Uso:  python crear_canvas.py <spec.json>

La bóveda sale de config_mba.json (campos base y boveda), en la carpeta de arriba de herramientas/.

spec.json (rutas relativas a la bóveda):
{
  "archivo": "Canvas - Aldi.canvas",
  "titulo": "Caso Aldi ↔ Drivers of Value Creation",
  "notas": ["02 Lecturas/Drivers of Value Creation.md"],          # notas técnicas (arriba, col. 1)
  "filas": [                                                      # 4-6 filas: concepto → evidencia
    {"concepto": "03 Conceptos/Modelo de negocio.md",
     "evidencia": "**Patrón de actividades**: ~1 400 SKU …",
     "etiqueta": "modelo de negocio"}
  ],
  "decision": "¿Debe Aldi acelerar su expansión en **EE. UU.**…?",
  "preguntas": ["¿Cómo crea valor Aldi?", "…"],
  "caso": "02 Lecturas/Aldi la tienda de descuento revelación.md"
}
No sobrescribe un canvas existente salvo con --sobrescribir.
"""
import hashlib, itertools, json, os, sys

_CFG = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config_mba.json"), encoding="utf-8"))
V = os.path.join(_CFG["base"], _CFG["boveda"])


def build(spec):
    seed = int(hashlib.md5(spec["archivo"].encode("utf-8")).hexdigest()[:4], 16)
    ids = (f"{seed:04x}{i:012x}" for i in itertools.count(1))
    nodes, edges = [], []
    y0 = 80
    for i, f in enumerate(spec.get("notas", [])):
        nodes.append({"id": next(ids), "type": "file", "file": f, "x": 0, "y": y0, "width": 420, "height": 140, "color": "5" if i == 0 else "4"})
        y0 += 160
    y = y0 + 40
    evid = []
    for r in spec["filas"]:
        a, b = next(ids), next(ids)
        cf = r["concepto"]
        nodes.append({"id": a, "type": "file", "file": cf, "x": 0, "y": y, "width": 420, "height": 180, "color": "5" if cf.startswith("03 Conceptos/") else "4"})
        nodes.append({"id": b, "type": "text", "text": r["evidencia"], "x": 640, "y": y, "width": 560, "height": 180, "color": "2"})
        e = {"id": next(ids), "fromNode": a, "fromSide": "right", "toNode": b, "toSide": "left", "toEnd": "arrow"}
        if r.get("etiqueta"):
            e["label"] = r["etiqueta"]
        edges.append(e)
        evid.append(b)
        y += 220
    H = y + 10 - 30
    mid = 30 + H // 2 - 300
    d, q, c = next(ids), next(ids), next(ids)
    nodes.append({"id": d, "type": "text", "text": "## DECISIÓN\n" + spec["decision"], "x": 1440, "y": mid, "width": 520, "height": 190, "color": "1"})
    nodes.append({"id": q, "type": "text", "text": "**Preguntas guía**\n" + "\n".join("- " + p for p in spec.get("preguntas", [])), "x": 1440, "y": mid + 230, "width": 520, "height": 220})
    nodes.append({"id": c, "type": "file", "file": spec["caso"], "x": 1440, "y": mid + 490, "width": 520, "height": 300, "color": "2"})
    edges.append({"id": next(ids), "fromNode": d, "fromSide": "bottom", "toNode": q, "toSide": "top"})
    for b in evid:
        edges.append({"id": next(ids), "fromNode": b, "fromSide": "right", "toNode": d, "toSide": "left", "toEnd": "arrow"})
    groups = [
        {"id": next(ids), "type": "group", "label": "1 · Conceptos de la(s) nota(s) técnica(s)", "x": -30, "y": 30, "width": 480, "height": H},
        {"id": next(ids), "type": "group", "label": "2 · Evidencia del caso", "x": 610, "y": 30, "width": 620, "height": H},
        {"id": next(ids), "type": "group", "label": "3 · Decisión", "x": 1410, "y": 30, "width": 580, "height": H},
        {"id": next(ids), "type": "text", "text": "# " + spec["titulo"], "x": -30, "y": -110, "width": 1990, "height": 100},
    ]
    return {"nodes": groups + nodes, "edges": edges}


def validar(path):
    js = json.load(open(path, encoding="utf-8"))
    allids = [n["id"] for n in js["nodes"]] + [e["id"] for e in js["edges"]]
    assert len(allids) == len(set(allids)), "ids duplicados"
    nid = {n["id"] for n in js["nodes"]}
    for e in js["edges"]:
        assert e["fromNode"] in nid and e["toNode"] in nid, "edge colgante"
    for n in js["nodes"]:
        if n["type"] == "file":
            assert os.path.exists(os.path.join(V, n["file"])), "no existe " + n["file"]
    return len(js["nodes"]), len(js["edges"])


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    # comprobar antes de escribir que todos los archivos existen
    faltan = [f for f in spec.get("notas", []) + [r["concepto"] for r in spec["filas"]] + [spec["caso"]]
              if not os.path.exists(os.path.join(V, f))]
    if faltan:
        sys.exit("ERROR: no existen en la bóveda: " + "; ".join(faltan))
    path = os.path.join(V, "04 Mapas", spec["archivo"])
    if os.path.exists(path) and "--sobrescribir" not in sys.argv:
        sys.exit("ERROR: ya existe " + spec["archivo"] + " (usa --sobrescribir si de verdad quieres reemplazarlo)")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(build(spec), fh, ensure_ascii=False, indent="\t")
    n, e = validar(path)
    print(f"OK {spec['archivo']}: {n} nodos, {e} aristas")


if __name__ == "__main__":
    main()
