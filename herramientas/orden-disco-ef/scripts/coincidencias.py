#!/usr/bin/env python3
"""Paso 3: coincidencias en documentos, estudios y Excel (solo lectura).

Uso: python3 coincidencias.py _reportes/inventario.csv [--claves claves.txt]
       [--umbral 0.35] [--salida _reportes]

claves.txt: una clave por línea (empresa, concepto, nombre, NIT...). Opcional: "grupo: clave"
            para etiquetar (ej. "empresa: Acme S.A.").
Genera:
  _reportes/coincidencias_entidades.csv  archivos que comparten claves
  _reportes/grupos_excel_estudios.json   grupos de documentos parecidos (TF-IDF + coseno)
                                         y de Excel/CSV con columnas u hojas en común
Requiere: scikit-learn, pypdf, python-docx, openpyxl (todos gratuitos).
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import defaultdict

from comun import escribir_csv, leer_csv

MAX_CHARS = 200_000


def texto_pdf(p):
    from pypdf import PdfReader
    r = PdfReader(p)
    return "\n".join((pg.extract_text() or "") for pg in r.pages[:60])


def texto_docx(p):
    import docx
    return "\n".join(par.text for par in docx.Document(p).paragraphs)


def hojas_excel(p, ext):
    """Devuelve (nombres_de_hojas, columnas, texto)."""
    if ext in (".csv", ".tsv"):
        with open(p, newline="", encoding="utf-8", errors="ignore") as f:
            filas = list(csv.reader(f, delimiter="\t" if ext == ".tsv" else ","))[:200]
        cab = [c.strip().lower() for c in (filas[0] if filas else []) if c.strip()]
        return [], cab, " ".join(" ".join(r) for r in filas)
    if ext in (".xlsx", ".xlsm"):
        import openpyxl
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
        nombres, cols, partes = [], [], []
        for ws in wb.worksheets:
            nombres.append(ws.title.strip().lower())
            for i, fila in enumerate(ws.iter_rows(values_only=True)):
                vals = [str(v) for v in fila if v is not None]
                if i == 0:
                    cols += [v.strip().lower() for v in vals if v.strip()]
                partes.append(" ".join(vals))
                if i > 200:
                    break
        wb.close()
        return nombres, cols, " ".join(partes)
    return [], [], ""


def extraer(f):
    p, ext = f["ruta"], f["ext"]
    try:
        if ext == ".pdf":
            return texto_pdf(p), [], []
        if ext == ".docx":
            return texto_docx(p), [], []
        if ext in (".txt", ".md"):
            return open(p, encoding="utf-8", errors="ignore").read(), [], []
        if f["tipo"] == "excel":
            hojas, cols, t = hojas_excel(p, ext)
            return t, hojas, cols
    except Exception as e:  # archivo dañado o protegido
        print(f"aviso: {p}: {e}", file=sys.stderr)
    return "", [], []


def cargar_claves(ruta):
    claves = []
    if not ruta:
        return claves
    for linea in open(ruta, encoding="utf-8"):
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        grupo, _, clave = linea.partition(":") if ":" in linea else ("clave", "", linea)
        claves.append((grupo.strip(), clave.strip()))
    return claves


def normal(s):
    return re.sub(r"\s+", " ", s.lower())


def grupos_por_similitud(ids, textos, umbral):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    if len(textos) < 2:
        return []
    m = TfidfVectorizer(max_features=50000, ngram_range=(1, 2), min_df=1,
                        strip_accents="unicode").fit_transform(textos)
    sim = cosine_similarity(m)
    padre = list(range(len(ids)))

    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            if sim[i, j] >= umbral:
                padre[raiz(i)] = raiz(j)
    g = defaultdict(list)
    for i in range(len(ids)):
        g[raiz(i)].append(i)
    salida = []
    for miembros in g.values():
        if len(miembros) > 1:
            pares = [sim[a, b] for k, a in enumerate(miembros) for b in miembros[k + 1:]]
            salida.append({"archivos": [ids[i] for i in miembros],
                           "similitud_media": round(float(sum(pares) / len(pares)), 3)})
    return sorted(salida, key=lambda x: -x["similitud_media"])


def grupos_excel(info, umbral=0.5):
    claves = list(info)
    usados, salida = set(), []
    for i, a in enumerate(claves):
        if a in usados:
            continue
        ca = set(info[a]["cols"]) | {"hoja:" + h for h in info[a]["hojas"]}
        grupo = [a]
        for b in claves[i + 1:]:
            cb = set(info[b]["cols"]) | {"hoja:" + h for h in info[b]["hojas"]}
            if ca and cb and len(ca & cb) / len(ca | cb) >= umbral:
                grupo.append(b)
                usados.add(b)
        if len(grupo) > 1:
            comunes = set.intersection(*[set(info[x]["cols"]) for x in grupo])
            salida.append({"archivos": grupo, "columnas_comunes": sorted(comunes)[:30]})
    return salida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("--claves")
    ap.add_argument("--umbral", type=float, default=0.35, help="similitud mínima de texto (0-1)")
    ap.add_argument("--salida", default="_reportes")
    a = ap.parse_args()

    claves = cargar_claves(a.claves)
    filas = [f for f in leer_csv(a.inventario) if f["tipo"] in ("documento", "excel")]
    copias = defaultdict(list)  # archivos idénticos: se leen una vez y heredan el resultado
    for f in filas:
        copias[f["sha256"] or f["ruta"]].append(f["ruta"])
    vistos, ids, textos, excel_info, hallazgos = set(), [], [], {}, []
    for f in filas:
        llave = f["sha256"] or f["ruta"]
        if llave in vistos:
            continue
        vistos.add(llave)
        texto, hojas, cols = extraer(f)
        texto = texto[:MAX_CHARS]
        base = normal(texto + " " + f["nombre"])
        for grupo, clave in claves:
            n = base.count(normal(clave))
            if n:
                for r in copias[llave]:
                    hallazgos.append({"ruta": r, "grupo": grupo, "clave": clave, "veces": n})
        if f["tipo"] == "excel" and (cols or hojas):
            excel_info[f["ruta"]] = {"cols": cols, "hojas": hojas}
        if len(texto.strip()) > 200:
            ids.append(f["ruta"])
            textos.append(texto)

    # archivos que comparten 2 o más claves = coincidencia fuerte
    por_archivo = defaultdict(set)
    for h in hallazgos:
        por_archivo[h["ruta"]].add(h["clave"])
    for h in hallazgos:
        h["claves_en_archivo"] = len(por_archivo[h["ruta"]])
        h["fuerte"] = "si" if h["claves_en_archivo"] >= 2 else "no"
    os.makedirs(a.salida, exist_ok=True)
    escribir_csv(os.path.join(a.salida, "coincidencias_entidades.csv"), hallazgos,
                 ["ruta", "grupo", "clave", "veces", "claves_en_archivo", "fuerte"])
    resultado = {
        "estudios_similares": grupos_por_similitud(ids, textos, a.umbral),
        "excel_mismas_columnas": grupos_excel(excel_info),
    }
    with open(os.path.join(a.salida, "grupos_excel_estudios.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    print(f"Leídos {len(filas)} documentos/excel. Claves halladas: {len(hallazgos)} "
          f"({len(por_archivo)} archivos). Grupos de texto: {len(resultado['estudios_similares'])}, "
          f"grupos de Excel: {len(resultado['excel_mismas_columnas'])}.")


if __name__ == "__main__":
    main()
