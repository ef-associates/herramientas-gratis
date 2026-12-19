#!/usr/bin/env python3
"""Deshace un movimiento: devuelve cada archivo a su lugar original. Nunca borra.

Uso: python3 deshacer.py _reportes/registro_movimientos.csv [--aprobado]
Sin --aprobado solo muestra lo que haría. Las copias (--copiar) no se deshacen: el original sigue en su lugar.
"""
import argparse
import os
import shutil

from comun import leer_csv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("registro")
    ap.add_argument("--aprobado", action="store_true")
    a = ap.parse_args()
    filas = [f for f in leer_csv(a.registro) if f["accion"] == "movido"]
    if not a.aprobado:
        print(f"SIMULACIÓN: se devolverían {len(filas)} archivos. Agregar --aprobado para hacerlo.")
        return
    ok = 0
    for f in reversed(filas):
        if os.path.exists(f["destino"]) and not os.path.exists(f["origen"]):
            os.makedirs(os.path.dirname(f["origen"]), exist_ok=True)
            shutil.move(f["destino"], f["origen"])
            ok += 1
        else:
            print(f"omitido (ya existe el original o falta el movido): {f['origen']}")
    print(f"Devueltos {ok} de {len(filas)} archivos.")


if __name__ == "__main__":
    main()
