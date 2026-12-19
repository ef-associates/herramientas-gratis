#!/usr/bin/env python3
"""Detector de marcas de IA en textos en español (parte de editor-ef, MIT).

Uso: python3 check_tells_es.py archivo.md [archivo2.md ...]
Muestra cada muletilla encontrada con su línea. No corrige: avisa.
"""
import re
import sys

PATRONES = {
    "Muletilla de relleno": [
        r"cabe (destacar|mencionar|señalar|resaltar)",
        r"es importante (destacar|mencionar|tener en cuenta|señalar|recordar)",
        r"vale la pena (mencionar|destacar|señalar)",
        r"sin lugar a dudas", r"sin duda alguna", r"no es ningún secreto",
        r"como bien sabemos", r"como (ya )?hemos visto", r"como mencionamos anteriormente",
        r"a lo largo y ancho", r"en definitiva", r"en resumidas cuentas",
        r"pero eso no es todo", r"aquí es donde entra en juego",
    ],
    "Apertura genérica": [
        r"en el (vertiginoso |cambiante |actual )?(mundo|universo|ámbito|panorama) (de|del|actual)",
        r"en la era (digital|moderna|actual)", r"en la actualidad,", r"hoy en día,",
    ],
    "Paralelismo negativo": [
        r"no (se trata )?solo de .{1,60}?,? sino (también )?",
        r"no es .{1,40}?, es ",
    ],
    "Falsa cercanía": [r"¿el resultado\?", r"¿la clave\?", r"¿la respuesta\?"],
    "Cierre moralizante": [
        r"al final del día", r"en última instancia", r"el verdadero (secreto|poder|valor)",
        r"la clave está en",
    ],
}


def revisar(ruta):
    total = 0
    with open(ruta, encoding="utf-8") as f:
        lineas = f.readlines()
    for n, linea in enumerate(lineas, 1):
        for grupo, pats in PATRONES.items():
            for p in pats:
                for m in re.finditer(p, linea, re.IGNORECASE):
                    total += 1
                    print(f"{ruta}:{n}: [{grupo}] «{m.group(0)}»")
    guiones = sum(l.count("—") for l in lineas)
    if guiones > max(3, len(lineas) // 10):
        print(f"{ruta}: aviso: {guiones} guiones largos, revisar exceso")
    return total


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    t = sum(revisar(r) for r in sys.argv[1:])
    print(f"TOTAL: {t} marca(s) de IA.")
    sys.exit(1 if t else 0)
