# -*- coding: utf-8 -*-
"""Verifica la bóveda de Obsidian del MBA y lista lo que falta pasar a ella.

Uso:
    python verificar_boveda.py                      revisión normal; termina en "RESULTADO: OK" o "RESULTADO: N problemas"
    python verificar_boveda.py --pendientes         PDF de las carpetas de sesión y .docx de apuntes que ninguna nota enlaza
    python verificar_boveda.py --mantenimiento      revisión normal + conceptos huérfanos, lecturas pendientes con
                                                    clase pasada y enlaces que se pueden corregir solos
    python verificar_boveda.py --mantenimiento --corregir-enlaces
                                                    además corrige los enlaces que difieren de UN archivo solo en
                                                    tildes o mayúsculas (conserva el alias)

Lee config_mba.json de la carpeta de arriba de herramientas/ (campos base, boveda y cursos).
Ignora .obsidian/, .trash/ y 99 Plantillas/.
"""
import json
import os
import re
import sys
import unicodedata
from datetime import date
from urllib.parse import unquote

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(KIT, "config_mba.json"), encoding="utf-8"))
BASE = CFG["base"]
V = os.path.join(BASE, CFG["boveda"])
IGNORAR = {".obsidian", ".trash", "99 Plantillas"}
SLUGS = {c.get("slug") for c in CFG.get("cursos", []) if c.get("slug")}
TIPOS_CON_TARJETAS = {"concepto", "caso", "nota técnica", "artículo"}

RE_LINK = re.compile(r"(?<!!)\[\[([^\]\|#]+)(#[^\]\|]*)?(\|[^\]]*)?\]\]")
RE_EMBED = re.compile(r"!\[\[([^\]\|#]+)")
RE_FILE = re.compile(r"<file:///([^>\n]+)>|\"file:///([^\"\n]+)\"|\(file:///([^)\s]+)\)")


def uris(texto):
    for m in RE_FILE.finditer(texto):
        yield m.group(1) or m.group(2) or m.group(3)


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def archivos_boveda():
    for raiz, dirs, files in os.walk(V):
        rel = os.path.relpath(raiz, V)
        if rel.split(os.sep)[0] in IGNORAR:
            dirs[:] = []
            continue
        for f in files:
            yield os.path.join(raiz, f)


def frontmatter(texto):
    if not texto.startswith("---"):
        return None, texto
    fin = texto.find("\n---", 3)
    if fin < 0:
        return False, texto
    fm = texto[3:fin]
    datos = {}
    for linea in fm.splitlines():
        m = re.match(r"^([^\s:#][^:]*):\s*(.*)$", linea)
        if m:
            datos[m.group(1).strip()] = m.group(2).strip().strip('"')
    return datos, texto[fin + 4:]


def sin_bloques_codigo(texto):
    """Devuelve (texto sin bloques ``` salvo mermaid, lista de bloques mermaid)."""
    salida, mermaid, dentro, tipo, buf = [], [], False, "", []
    for linea in texto.splitlines():
        if linea.strip().startswith("```"):
            if not dentro:
                dentro, tipo, buf = True, linea.strip()[3:].strip(), []
            else:
                if tipo == "mermaid":
                    mermaid.append(buf)
                dentro = False
            salida.append("")
            continue
        salida.append("" if dentro else linea)
        if dentro:
            buf.append(linea)
    return "\n".join(salida), mermaid


def ruta_de_uri(uri):
    r = unquote(uri)
    return r.replace("/", "\\") if os.name == "nt" else "/" + r.lstrip("/")


def indice():
    nombres = {}
    for p in archivos_boveda():
        base, ext = os.path.splitext(os.path.basename(p))
        clave = (base if ext == ".md" else os.path.basename(p)).lower()
        nombres.setdefault(clave, []).append(p)
    return nombres


def verificar(mantenimiento=False, corregir=False):
    problemas, avisos = [], []
    nombres = indice()
    por_sin_tildes = {}
    for k in nombres:
        por_sin_tildes.setdefault(sin_tildes(k), []).append(k)
    entrantes = {}
    correcciones = []

    for p in archivos_boveda():
        rel = os.path.relpath(p, V)
        if p.endswith(".canvas"):
            try:
                js = json.load(open(p, encoding="utf-8"))
                ids = [n["id"] for n in js.get("nodes", [])] + [e["id"] for e in js.get("edges", [])]
                if len(ids) != len(set(ids)):
                    problemas.append(f"CANVAS ids duplicados: {rel}")
                nid = {n["id"] for n in js.get("nodes", [])}
                for e in js.get("edges", []):
                    if e["fromNode"] not in nid or e["toNode"] not in nid:
                        problemas.append(f"CANVAS arista colgante: {rel}")
                        break
                for n in js.get("nodes", []):
                    if n.get("type") == "file" and not os.path.exists(os.path.join(V, n["file"])):
                        problemas.append(f"CANVAS archivo inexistente: {rel} → {n['file']}")
            except Exception as e:
                problemas.append(f"CANVAS JSON inválido: {rel} ({e})")
            continue
        if not p.endswith(".md"):
            continue
        texto = open(p, encoding="utf-8").read()
        if texto.startswith("﻿"):
            problemas.append(f"BOM al inicio: {rel}")
            texto = texto.lstrip("﻿")
        fm, cuerpo = frontmatter(texto)
        if fm is False:
            problemas.append(f"FRONTMATTER sin cerrar: {rel}")
            fm = {}
        fm = fm or {}
        limpio, mermaids = sin_bloques_codigo(cuerpo)
        fm_texto = texto[:len(texto) - len(cuerpo)] if fm else ""
        if re.search(r"\[\[CURSO( \d)?\]\]|\{\{(title|date)", texto):
            problemas.append(f"PLANTILLA sin llenar (CURSO o {{{{title}}}}): {rel}")

        # enlaces [[...]]
        for m in list(RE_LINK.finditer(fm_texto)) + list(RE_LINK.finditer(limpio)):
            destino = m.group(1).strip().rstrip("\\")
            clave = os.path.basename(destino).lower()
            if clave.endswith(".md"):
                clave = clave[:-3]
            entrantes.setdefault(clave, set()).add(rel)
            if clave in nombres:
                continue
            candidatos = por_sin_tildes.get(sin_tildes(clave), [])
            if len(candidatos) == 1:
                real = os.path.splitext(os.path.basename(nombres[candidatos[0]][0]))[0] if not candidatos[0].endswith(".canvas") else os.path.basename(nombres[candidatos[0]][0])
                correcciones.append((p, m.group(0), m.group(0).replace(m.group(1), real, 1)))
                avisos.append(f"ENLACE corregible: {rel}: [[{destino}]] → [[{real}]]")
            else:
                problemas.append(f"ENLACE roto: {rel}: [[{destino}]]")
        for m in RE_EMBED.finditer(limpio):
            clave = os.path.basename(m.group(1).strip()).lower()
            if clave not in nombres and os.path.splitext(clave)[0] not in nombres:
                problemas.append(f"IMAGEN o nota embebida inexistente: {rel}: {m.group(1)}")

        # enlaces file:///
        for uri in uris(texto):
            ruta = ruta_de_uri(uri)
            if "RUTA/ABSOLUTA" in ruta:
                continue
            if not os.path.exists(ruta):
                problemas.append(f"ARCHIVO externo inexistente: {rel}: {ruta}")

        # mermaid
        for bloque in mermaids:
            for linea in bloque:
                if linea.count('"') % 2:
                    problemas.append(f"MERMAID comillas impares: {rel}: {linea.strip()[:60]}")

        # tablas sin línea en blanco antes
        lineas = limpio.splitlines()
        for i, linea in enumerate(lineas[1:], 1):
            prev = lineas[i - 1].strip()
            if linea.startswith("|") and prev and not prev.startswith(("|", "#")):
                problemas.append(f"TABLA sin línea en blanco antes: {rel} (línea {i + 1} del cuerpo)")

        # por-completar
        if "por-completar" in texto:
            problemas.append(f"TAG por-completar: {rel}")

        # tarjetas
        tipo = fm.get("tipo", "")
        if tipo in TIPOS_CON_TARJETAS:
            if "## Tarjetas" not in limpio:
                problemas.append(f"TARJETAS faltan: {rel}")
            else:
                sec = limpio.split("## Tarjetas", 1)[1]
                etiquetas = set(re.findall(r"#flashcards/([\w-]+)", sec))
                if re.search(r"#flashcards(?![/\w])", sec):
                    problemas.append(f"TARJETAS con #flashcards sin curso: {rel}")
                if not etiquetas:
                    problemas.append(f"TARJETAS sin etiqueta de mazo: {rel}")
                elif SLUGS and etiquetas - SLUGS:
                    problemas.append(f"TARJETAS mazo desconocido {sorted(etiquetas - SLUGS)}: {rel}")
                if "::" not in sec and "\n?\n" not in sec:
                    problemas.append(f"TARJETAS vacías: {rel}")
            for i, linea in enumerate(limpio.splitlines()):
                if "==" in linea and not linea.startswith("|") and not linea.startswith("==Resaltado=="):
                    avisos.append(f"RESALTADO == fuera de la tabla (Spaced Repetition lo vuelve tarjeta): {rel}: {linea.strip()[:50]}")
                    break

        # mantenimiento: lecturas pendientes con clase pasada
        if mantenimiento and fm.get("estado") == "pendiente" and fm.get("fecha_clase", "") and fm["fecha_clase"] < date.today().isoformat():
            avisos.append(f"LECTURA pendiente con clase pasada ({fm['fecha_clase']}): {rel}")

    if mantenimiento:
        for p in archivos_boveda():
            rel = os.path.relpath(p, V)
            if rel.startswith("03 Conceptos") and p.endswith(".md"):
                clave = os.path.splitext(os.path.basename(p))[0].lower()
                if not entrantes.get(clave):
                    avisos.append(f"CONCEPTO huérfano (nadie lo enlaza): {rel}")

    if corregir and correcciones:
        por_archivo = {}
        for p, antes, despues in correcciones:
            por_archivo.setdefault(p, []).append((antes, despues))
        for p, cambios in por_archivo.items():
            t = open(p, encoding="utf-8").read()
            for antes, despues in cambios:
                t = t.replace(antes, despues)
                print(f"CORREGIDO {os.path.relpath(p, V)}: {antes} → {despues}")
            open(p, "w", encoding="utf-8", newline="\n").write(t)

    for a in avisos:
        print("AVISO  " + a)
    for pr in problemas:
        print("ERROR  " + pr)
    print("RESULTADO: OK" if not problemas else f"RESULTADO: {len(problemas)} problemas")
    return not problemas


def pendientes():
    enlazados = set()
    for p in archivos_boveda():
        if p.endswith(".md"):
            for uri in uris(open(p, encoding="utf-8").read()):
                enlazados.add(os.path.normcase(os.path.normpath(ruta_de_uri(uri))))
    carpetas = set()
    for c in CFG.get("cursos", []):
        carpetas.add(os.path.join(BASE, c.get("carpeta_modulo", CFG.get("modulo_actual", "")), c["nombre"]))
    n = faltan = 0
    for carpeta in sorted(carpetas):
        if not os.path.isdir(carpeta):
            print(f"ERROR  no existe la carpeta del curso (debe llamarse como el campo nombre de config_mba.json): {carpeta}")
            faltan += 1
            continue
        for raiz, dirs, files in os.walk(carpeta):
            dirs[:] = [d for d in dirs if d not in ("_Duplicados", "Audio", "00_Programa")]
            if not re.match(r"^\d\d Sesi", os.path.basename(raiz)):
                continue
            for f in sorted(files):
                ext = os.path.splitext(f)[1].lower()
                if ext not in (".pdf", ".docx") or f.startswith("~$"):
                    continue
                ruta = os.path.normcase(os.path.normpath(os.path.join(raiz, f)))
                if ruta not in enlazados:
                    print(f"{'PDF' if ext == '.pdf' else 'APUNTES'}\t{os.path.relpath(os.path.join(raiz, f), BASE)}")
                    n += 1
    print(f"PENDIENTES: {n}")
    print("(Si el mismo texto está en dos idiomas, basta una nota de la versión en español que enlace la otra.)")
    return faltan == 0


if __name__ == "__main__":
    if not os.path.isdir(V):
        sys.exit(f"ERROR: no existe la bóveda {V}")
    if "--pendientes" in sys.argv:
        sys.exit(0 if pendientes() else 1)
    else:
        ok = verificar("--mantenimiento" in sys.argv, "--corregir-enlaces" in sys.argv)
        sys.exit(0 if ok else 1)
