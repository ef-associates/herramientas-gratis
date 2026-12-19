#!/usr/bin/env python3
"""Paso 7: ejecuta el plan aprobado. Nunca borra.

Uso:
  python3 ejecutar.py _reportes/plan_movimientos.csv              (simulación: solo muestra)
  python3 ejecutar.py _reportes/plan_movimientos.csv --aprobado   (mueve de verdad)
  python3 ejecutar.py _reportes/plan_movimientos.csv --aprobado --copiar   (copia, deja el original)

- Si el destino ya existe, agrega el sufijo __origen-<carpeta> (y un número si hace falta).
- Verifica el tamaño después de cada movimiento.
- Guarda _reportes/registro_movimientos.csv para poder deshacer con deshacer.py.
"""
import argparse
import os
import shutil

from comun import escribir_csv, leer_csv


def destino_libre(dest, origen):
    if not os.path.exists(dest):
        return dest
    base, ext = os.path.splitext(dest)
    sufijo = os.path.basename(os.path.dirname(origen)) or "raiz"
    cand = f"{base}__origen-{sufijo}{ext}"
    n = 2
    while os.path.exists(cand):
        cand = f"{base}__origen-{sufijo}-{n}{ext}"
        n += 1
    return cand


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--aprobado", action="store_true")
    ap.add_argument("--copiar", action="store_true")
    ap.add_argument("--registro", default="")
    a = ap.parse_args()

    plan = leer_csv(a.plan)
    if not a.aprobado:
        print(f"SIMULACIÓN: se {'copiarían' if a.copiar else 'moverían'} {len(plan)} archivos. "
              f"Nada cambió. Para ejecutar, agregar --aprobado.")
        for p in plan[:15]:
            print(f"  {p['origen']}  ->  {p['destino']}")
        return

    registro = a.registro or os.path.join(os.path.dirname(os.path.abspath(a.plan)), "registro_movimientos.csv")
    hechos, fallos = [], 0
    for p in plan:
        o = p["origen"]
        if not os.path.exists(o):
            fallos += 1
            print(f"falta origen: {o}")
            continue
        d = destino_libre(p["destino"], o)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        tam = os.path.getsize(o)
        try:
            (shutil.copy2 if a.copiar else shutil.move)(o, d)
            if os.path.getsize(d) != tam:
                raise OSError("tamaño distinto tras mover")
            hechos.append({"origen": o, "destino": d, "accion": "copia" if a.copiar else "movido"})
        except OSError as e:
            fallos += 1
            print(f"error con {o}: {e}")
        if len(hechos) % 200 == 0 and hechos:
            escribir_csv(registro, hechos, ["origen", "destino", "accion"])
    escribir_csv(registro, hechos, ["origen", "destino", "accion"])
    print(f"Listo: {len(hechos)} archivos, {fallos} con problemas. Registro: {registro}")


if __name__ == "__main__":
    main()
