#!/usr/bin/env python3
"""Paso 6: arma el plan de movimientos (dry-run, no mueve nada).

Uso: python3 plan.py --destino RUTA/DISCO_ORDENADO [--reportes _reportes]
Lee los reportes de los pasos anteriores que existan (inventario, duplicados, coincidencias, correcciones,
grupos, diseno, fotos, videos) y escribe _reportes/plan_movimientos.csv con origen, destino y motivo,
más un resumen de impacto en pantalla. Los archivos de tipo "otro" no se tocan.
"""
import argparse
import json
import os
import re
from collections import Counter, defaultdict

from comun import escribir_csv, leer_csv


def limpio(s):
    s = re.sub(r"[^\w\s\-.]", "", s, flags=re.UNICODE).strip()
    return re.sub(r"\s+", "_", s)[:60] or "sin_nombre"


def cargar(reportes, nombre):
    p = os.path.join(reportes, nombre)
    if not os.path.exists(p):
        return None
    if p.endswith(".json"):
        return json.load(open(p, encoding="utf-8"))
    return leer_csv(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--destino", required=True)
    ap.add_argument("--reportes", default="_reportes")
    a = ap.parse_args()
    D, R = a.destino, a.reportes

    inv = cargar(R, "inventario.csv") or []
    dup = cargar(R, "duplicados.csv") or []
    coin = cargar(R, "coincidencias_entidades.csv") or []
    grupos = cargar(R, "grupos_excel_estudios.json") or {}
    dis = {x["ruta"]: x for x in (cargar(R, "diseno.csv") or [])}
    fot = {x["ruta"]: x for x in (cargar(R, "fotos.csv") or [])}
    for c in cargar(R, "correcciones.csv") or []:  # decisiones tomadas en revisar.html
        if c["ruta"] in fot:
            fot[c["ruta"]] = dict(fot[c["ruta"]], destino=c["destino"], personas="corregido a mano")
    vid = {x["ruta"]: x for x in (cargar(R, "videos.csv") or [])}

    raiz_comun = os.path.commonpath([f["ruta"] for f in inv]) if inv else ""
    duplicados = {x["ruta"] for x in dup if x["rol"] == "duplicado"}

    # documentos: clave principal = la clave más repetida en coincidencias fuertes
    clave_doc = {}
    por_ruta = defaultdict(Counter)
    for c in coin:
        por_ruta[c["ruta"]][c["clave"]] += int(c["veces"])
    for r, cnt in por_ruta.items():
        clave_doc[r] = cnt.most_common(1)[0][0]
    grupo_texto, grupo_excel = {}, {}
    for i, g in enumerate(grupos.get("estudios_similares", []), 1):
        for r in g["archivos"]:
            grupo_texto[r] = f"grupo_{i:03d}"
    for i, g in enumerate(grupos.get("excel_mismas_columnas", []), 1):
        for r in g["archivos"]:
            grupo_excel[r] = f"grupo_{i:03d}"

    plan = []
    for f in inv:
        r, t = f["ruta"], f["tipo"]
        rel = os.path.relpath(r, raiz_comun) if raiz_comun else f["nombre"]
        anio = (f["modificado"] or "sin_fecha")[:4]
        if r in duplicados:
            dest, motivo = os.path.join(D, "_cuarentena_duplicados", rel), "duplicado exacto (SHA-256)"
        elif t == "documento":
            if r in clave_doc:
                dest = os.path.join(D, "01_DOCUMENTOS_Y_ESTUDIOS", "por_empresa_o_concepto", limpio(clave_doc[r]), f["nombre"])
                motivo = f"contiene: {clave_doc[r]}"
            elif r in grupo_texto:
                dest = os.path.join(D, "01_DOCUMENTOS_Y_ESTUDIOS", "estudios_similares", grupo_texto[r], f["nombre"])
                motivo = "texto parecido a otros"
            else:
                dest = os.path.join(D, "01_DOCUMENTOS_Y_ESTUDIOS", "otros", anio, f["nombre"])
                motivo = "documento sin coincidencias"
        elif t == "excel":
            sub = grupo_excel.get(r) or (limpio(clave_doc[r]) if r in clave_doc else anio)
            dest = os.path.join(D, "04_EXCEL_Y_DATOS", sub, f["nombre"])
            motivo = "mismas columnas que otros" if r in grupo_excel else ("contiene: " + clave_doc[r] if r in clave_doc else "por año")
        elif t == "diseno":
            x = dis.get(r)
            if x and x["destino"] == "cdr_revision_manual":
                dest, motivo = os.path.join(D, "02_DISENO_PSD_CDR", "cdr_revision_manual", f["nombre"]), x["detalle"]
            else:
                proy = limpio(x["proyecto"]) if x else "sin_analizar"
                dest, motivo = os.path.join(D, "02_DISENO_PSD_CDR", "proyectos_agrupados", proy, f["nombre"]), "proyecto de diseño"
        elif t == "foto":
            x = fot.get(r)
            sub = x["destino"] if x else os.path.join("sin_clasificar", anio)
            dest = os.path.join(D, "03_FOTOS", sub, f["nombre"])
            motivo = (f"rostros={x['rostros']} {x['personas']}".strip() if x else "fotos.py no ejecutado")
        elif t == "video":
            x = vid.get(r)
            periodo = (x["periodo"] if x and x["periodo"] else anio).replace("/", os.sep)
            sub = x["destino"] if x and x["destino"] not in ("por_fecha", "") else ""
            dest = os.path.join(D, "05_VIDEOS", sub, periodo, f["nombre"]) if sub else os.path.join(D, "05_VIDEOS", periodo, f["nombre"])
            motivo = (x["nota"] or x["destino"]) if x else "videos.py no ejecutado"
        else:
            continue
        plan.append({"origen": r, "destino": dest, "tipo": t, "bytes": f["bytes"], "motivo": motivo})

    escribir_csv(os.path.join(R, "plan_movimientos.csv"), plan, ["origen", "destino", "tipo", "bytes", "motivo"])
    print(f"PLAN (nada se movió todavía): {len(plan)} archivos, "
          f"{sum(int(p['bytes']) for p in plan) / 1e9:.2f} GB -> {os.path.join(R, 'plan_movimientos.csv')}")
    carpetas = Counter(os.path.relpath(p["destino"], D).split(os.sep)[0] for p in plan)
    for c, n in sorted(carpetas.items()):
        print(f"  {c}: {n}")
    sin_mover = len(inv) - len(plan)
    if sin_mover:
        print(f"  (sin tocar: {sin_mover} archivos de tipo 'otro')")


if __name__ == "__main__":
    main()
