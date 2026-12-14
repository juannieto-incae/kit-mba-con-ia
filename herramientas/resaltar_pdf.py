"""Resalta en un PDF las frases clave de una lectura (anotaciones reales de Acrobat).

Uso:
    python resaltar_pdf.py <spec.json> [<spec2.json> ...] [--prueba]
    python resaltar_pdf.py --faltan [AAAA-MM-DD]   lista las notas de 02 Lecturas con fecha_clase
                                                  desde esa fecha (hoy por defecto) cuyo PDF aún no
                                                  tiene resaltados de la IA ni spec
    python resaltar_pdf.py --pendientes           aplica las specs de herramientas/resaltados cuyo PDF
                                                  todavía no tiene resaltados (p. ej. Acrobat estaba abierto)

Cada spec (JSON) trae:
    {"pdf": "<ruta absoluta>",
     "items": [{"p": 4, "c": "dato|clave|pregunta", "de": "texto inicial",
                "a": "texto final (opcional)", "nota": "comentario corto"}]}

- "de" y "a" se buscan en el texto de la página con los espacios colapsados
  (como sale de pymupdf); el resaltado va desde el inicio de "de" hasta el final de "a".
- Colores: dato = amarillo (cifras), clave = verde (dilema, ideas, decisiones),
  pregunta = rosado (pistas para las preguntas del caso). El celeste queda para el usuario.
- Autor de las anotaciones: "IA". Antes de resaltar borra las de "IA"
  que ya hubiera (se puede volver a correr), nunca las del usuario.
- Si una frase cae sobre un resaltado del usuario, se salta y se informa.
- Guarda de forma incremental en el mismo archivo. Con --prueba no guarda.
"""
import json
import os
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import pymupdf

AUTOR = "IA"
COLORES = {
    "dato": (1.0, 0.92, 0.0),       # amarillo
    "clave": (0.45, 0.88, 0.45),    # verde
    "pregunta": (1.0, 0.6, 0.78),   # rosado
}
ETIQUETAS = {"dato": "Dato / cifra", "clave": "Idea clave / dilema", "pregunta": "Pregunta del caso"}
LEYENDA = (
    "Resaltados de la IA\n"
    "Amarillo = datos y cifras\n"
    "Verde = dilema, ideas centrales y decisiones\n"
    "Rosado = pistas para las preguntas del caso (la nota dice cuál)\n"
    "Tu celeste queda intacto. Para ver solo estos: panel Comentarios > filtrar por autor 'IA'."
)


def palabras_y_texto(page):
    words = page.get_text("words", sort=True)
    partes, mapa, pos = [], [], 0
    for i, w in enumerate(words):
        t = w[4]
        partes.append(t)
        mapa.append((pos, pos + len(t), i))
        pos += len(t) + 1
    return words, " ".join(partes), mapa


def rects_de(words, mapa, ini, fin):
    sel = [i for (a, b, i) in mapa if b > ini and a < fin]
    lineas = {}
    orden = []
    for i in sel:
        w = words[i]
        k = (w[5], w[6])
        if k not in lineas:
            lineas[k] = pymupdf.Rect(w[:4])
            orden.append(k)
        else:
            lineas[k] |= pymupdf.Rect(w[:4])
    return [lineas[k] for k in orden]


def solapa_usuario(rects, user_rects):
    for r in rects:
        for u in user_rects:
            inter = r & u
            if not inter.is_empty and inter.get_area() > 0.3 * r.get_area():
                return True
    return False


def procesar(spec_path, prueba):
    spec = json.load(open(spec_path, encoding="utf-8"))
    ruta = spec["pdf"]
    if not prueba:
        try:
            open(ruta, "r+b").close()
        except PermissionError:
            print(f"BLOQUEADO (¿abierto en Acrobat?): {ruta}")
            return False
    doc = pymupdf.open(ruta)
    borradas = 0
    for page in doc:
        for a in list(page.annots()):
            if a.info.get("title") == AUTOR:
                page.delete_annot(a)
                borradas += 1
    cache = {}
    ok = fallos = saltos = 0
    for it in spec["items"]:
        pno = it["p"] - 1
        page = doc[pno]
        if pno not in cache:
            words, texto, mapa = palabras_y_texto(page)
            user = [a.rect for a in page.annots() if a.type[0] == pymupdf.PDF_ANNOT_HIGHLIGHT
                    and a.info.get("title") != AUTOR]
            cache[pno] = (words, texto, mapa, user)
        words, texto, mapa, user = cache[pno]
        ini = texto.find(it["de"])
        if ini < 0 or texto.find(it["de"], ini + 1) >= 0 and "a" not in it:
            print(f"  NO ENCONTRADO p{it['p']}: {it['de'][:60]!r}" if ini < 0 else
                  f"  AMBIGUO p{it['p']}: {it['de'][:60]!r}")
            fallos += 1
            continue
        if it.get("a"):
            j = texto.find(it["a"], ini)
            if j < 0:
                print(f"  FIN NO ENCONTRADO p{it['p']}: {it['a'][:60]!r}")
                fallos += 1
                continue
            fin = j + len(it["a"])
        else:
            fin = ini + len(it["de"])
        if fin - ini > 900:
            print(f"  DEMASIADO LARGO p{it['p']} ({fin - ini} car.): {it['de'][:50]!r}")
            fallos += 1
            continue
        rects = rects_de(words, mapa, ini, fin)
        if solapa_usuario(rects, user):
            print(f"  SALTADO (ya lo resaltaste tú) p{it['p']}: {it['de'][:60]!r}")
            saltos += 1
            continue
        annot = page.add_highlight_annot(rects)
        annot.set_colors(stroke=COLORES[it["c"]])
        annot.set_info(title=AUTOR, subject=ETIQUETAS[it["c"]], content=it.get("nota", ""))
        annot.update()
        ok += 1
    p1 = doc[0]
    nota = p1.add_text_annot(pymupdf.Point(p1.rect.width - 30, 20), LEYENDA, icon="Comment")
    nota.set_info(title=AUTOR, subject="Leyenda de colores")
    nota.set_colors(stroke=COLORES["clave"])
    nota.update()
    nombre = ruta.replace("\\", "/").split("/")[-1]
    print(f"{nombre}: {ok} resaltados, {fallos} fallos, {saltos} saltados, {borradas} previos de la IA reemplazados")
    if not prueba:
        doc.save(ruta, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
    doc.close()
    return fallos == 0


_KIT = Path(__file__).resolve().parent.parent
_CFG = json.load(open(_KIT / "config_mba.json", encoding="utf-8"))
SPECS = Path(__file__).resolve().parent / "resaltados"
LECTURAS = Path(_CFG["base"]) / _CFG["boveda"] / "02 Lecturas"


def tiene_resaltados(ruta):
    try:
        doc = pymupdf.open(ruta)
    except Exception:
        return None
    n = sum(1 for p in doc for a in p.annots() if a.info.get("title") == AUTOR)
    doc.close()
    return n > 0


def specs_por_pdf():
    out = {}
    for s in SPECS.glob("*.json"):
        try:
            out[os.path.normcase(json.load(open(s, encoding="utf-8"))["pdf"])] = s
        except Exception as e:
            print(f"SPEC ILEGIBLE {s.name}: {e}")
    return out


def faltan(desde):
    specs = specs_por_pdf()
    n = 0
    for nota in sorted(LECTURAS.glob("*.md")):
        t = nota.read_text(encoding="utf-8")
        fm = t.split("---", 2)[1] if t.startswith("---") else ""
        g = lambda k: (re.search(rf"^{k}: *\"?(.*?)\"? *$", fm, re.M) or [None, ""])[1]
        fecha, pdf, tipo = g("fecha_clase"), g("pdf"), g("tipo")
        if g("resaltar") == "no" or not pdf.startswith("file:///") or not fecha or fecha < desde:
            continue
        ruta = unquote(pdf[len("file:///"):])
        ruta = ruta.replace("/", "\\") if os.name == "nt" else "/" + ruta.lstrip("/")
        if not os.path.exists(ruta):
            print(f"FALTA PDF\t{fecha}\t{nota.stem}\t{ruta}")
            continue
        if os.path.normcase(ruta) in specs:
            continue
        r = tiene_resaltados(ruta)
        if r is False:
            print(f"SIN RESALTAR\t{fecha}\t{tipo}\t{nota.stem}\t{ruta}")
            n += 1
    print(f"POR RESALTAR: {n}")


def pendientes():
    hechos = n = 0
    for ruta, spec in specs_por_pdf().items():
        r = tiene_resaltados(json.load(open(spec, encoding="utf-8"))["pdf"])
        if r is False:
            n += 1
            procesar(str(spec), False)
        elif r:
            hechos += 1
    print(f"SPECS PENDIENTES APLICADAS: {n} (ya resaltadas: {hechos})")


if __name__ == "__main__":
    if "--faltan" in sys.argv:
        resto = [a for a in sys.argv[1:] if not a.startswith("--")]
        faltan(resto[0] if resto else date.today().isoformat())
        sys.exit(0)
    if "--pendientes" in sys.argv:
        pendientes()
        sys.exit(0)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    prueba = "--prueba" in sys.argv
    todo_ok = all([procesar(a, prueba) for a in args])
    sys.exit(0 if todo_ok else 1)
