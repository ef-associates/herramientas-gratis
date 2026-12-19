#!/usr/bin/env python3
"""Paso 4: clasificar archivos de diseño .psd/.psb/.cdr (solo lectura).

Uso: python3 diseno.py _reportes/inventario.csv [-o _reportes/diseno.csv] [--miniaturas _reportes/miniaturas]
- PSD/PSB: lee tamaño, modo de color y nombres de capas con psd-tools (pip install psd-tools).
  Agrupa por proyecto = carpeta + prefijo del nombre.
- CDR: CorelDRAW X4 o posterior es un ZIP con miniatura interna; si se encuentra, se extrae y el archivo
  se agrupa como el PSD. Si no hay miniatura verificable va a cdr_revision_manual.
"""
import argparse
import os
import re
import zipfile

from comun import escribir_csv, leer_csv


def prefijo(nombre):
    base = os.path.splitext(nombre)[0].lower()
    base = re.sub(r"[\s_\-]*(v\d+|final\d*|copia|copy|\(\d+\)|\d{1,3})$", "", base)
    return re.split(r"[\s_\-]+", base)[0] if base else "sin_nombre"


def leer_psd(p):
    from psd_tools import PSDImage
    psd = PSDImage.open(p)
    capas = [c.name for c in psd.descendants()][:15]
    return f"{psd.width}x{psd.height} {psd.color_mode.name}", "; ".join(capas)


def miniatura_cdr(p, destino):
    try:
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                if "thumbnail" in n.lower() or n.lower().endswith((".png", ".bmp")):
                    if destino:
                        os.makedirs(destino, exist_ok=True)
                        salida = os.path.join(destino, os.path.basename(p) + os.path.splitext(n)[1])
                        with open(salida, "wb") as f:
                            f.write(z.read(n))
                        return salida
                    return n
    except (zipfile.BadZipFile, OSError):
        pass
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("-o", default="_reportes/diseno.csv")
    ap.add_argument("--miniaturas", default="")
    a = ap.parse_args()

    filas = []
    for f in leer_csv(a.inventario):
        if f["ext"] not in (".psd", ".psb", ".cdr"):
            continue
        carpeta = os.path.basename(os.path.dirname(f["ruta"])) or "raiz"
        proyecto = f"{carpeta}__{prefijo(f['nombre'])}"
        fila = {"ruta": f["ruta"], "ext": f["ext"], "proyecto": proyecto, "detalle": "", "capas": "",
                "destino": "proyectos_agrupados"}
        if f["ext"] == ".cdr":
            mini = miniatura_cdr(f["ruta"], a.miniaturas)
            if mini:
                fila["detalle"] = f"miniatura: {mini}"
            else:
                fila["destino"] = "cdr_revision_manual"
                fila["detalle"] = "sin miniatura verificable"
        else:
            try:
                fila["detalle"], fila["capas"] = leer_psd(f["ruta"])
            except ImportError:
                fila["detalle"] = "instalar psd-tools para leer capas"
            except Exception as e:
                fila["detalle"] = f"no legible: {e}"[:120]
        filas.append(fila)
    escribir_csv(a.o, filas, ["ruta", "ext", "proyecto", "detalle", "capas", "destino"])
    manual = sum(1 for x in filas if x["destino"] == "cdr_revision_manual")
    print(f"Diseño: {len(filas)} archivos, {len({x['proyecto'] for x in filas})} proyectos, "
          f"{manual} CDR a revisión manual -> {a.o}")


if __name__ == "__main__":
    main()
