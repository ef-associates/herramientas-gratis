#!/usr/bin/env python3
"""Paso 1: inventario base (solo lectura).

Uso: python3 inventario.py CARPETA [-o _reportes/inventario.csv] [--sin-hash]
Guarda ruta, tamaño, fecha, extensión, tipo y hash SHA-256 de cada archivo.
"""
import argparse
import datetime as dt
import os
import sys

from comun import IGNORAR_DIRS, escribir_csv, sha256, tipo_de

CAMPOS = ["ruta", "nombre", "ext", "tipo", "bytes", "modificado", "sha256"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("-o", default="_reportes/inventario.csv")
    ap.add_argument("--sin-hash", action="store_true", help="más rápido, sin detección de duplicados")
    a = ap.parse_args()

    filas, errores = [], 0
    for raiz, dirs, archivos in os.walk(a.carpeta):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS and not d.startswith(".")]
        for n in archivos:
            p = os.path.join(raiz, n)
            try:
                st = os.stat(p)
                ext = os.path.splitext(n)[1].lower()
                filas.append({
                    "ruta": os.path.abspath(p), "nombre": n, "ext": ext, "tipo": tipo_de(ext),
                    "bytes": st.st_size,
                    "modificado": dt.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
                    "sha256": "" if a.sin_hash else sha256(p),
                })
            except OSError as e:
                errores += 1
                print(f"aviso: no se pudo leer {p}: {e}", file=sys.stderr)
            if len(filas) % 1000 == 0 and filas:
                print(f"... {len(filas)} archivos", file=sys.stderr)
    escribir_csv(a.o, filas, CAMPOS)
    resumen = {}
    for f in filas:
        resumen[f["tipo"]] = resumen.get(f["tipo"], 0) + 1
    print(f"Inventario: {len(filas)} archivos, {errores} errores -> {a.o}")
    print("Por tipo: " + ", ".join(f"{k}={v}" for k, v in sorted(resumen.items())))


if __name__ == "__main__":
    main()
