#!/usr/bin/env python3
"""Paso 2: duplicados exactos por SHA-256 (solo lectura).

Uso: python3 duplicados.py _reportes/inventario.csv [-o _reportes/duplicados.csv]
En cada grupo conserva como original el más antiguo (y, si empatan, la ruta más corta).
Los demás se marcan para ir a _cuarentena_duplicados/ (nunca a borrado).
"""
import argparse
from collections import defaultdict

from comun import escribir_csv, leer_csv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("-o", default="_reportes/duplicados.csv")
    a = ap.parse_args()

    grupos = defaultdict(list)
    for f in leer_csv(a.inventario):
        if f["sha256"] and int(f["bytes"]) > 0:
            grupos[f["sha256"]].append(f)

    filas, bytes_libres = [], 0
    for h, fs in grupos.items():
        if len(fs) < 2:
            continue
        fs.sort(key=lambda x: (x["modificado"], len(x["ruta"])))
        for i, f in enumerate(fs):
            rol = "original" if i == 0 else "duplicado"
            if rol == "duplicado":
                bytes_libres += int(f["bytes"])
            filas.append({"sha256": h, "rol": rol, "ruta": f["ruta"], "bytes": f["bytes"],
                          "original": fs[0]["ruta"]})
    escribir_csv(a.o, filas, ["sha256", "rol", "ruta", "bytes", "original"])
    n = sum(1 for f in filas if f["rol"] == "duplicado")
    print(f"Duplicados: {n} archivos en {len({f['sha256'] for f in filas})} grupos, "
          f"{bytes_libres / 1e6:.1f} MB a cuarentena -> {a.o}")


if __name__ == "__main__":
    main()
