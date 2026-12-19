#!/usr/bin/env python3
"""Paso 5c: pantalla de revisión de fotos y videos dudosos (Sí / No), sin instalar nada.

Uso: python3 revisar.py --reportes _reportes [--incluir revisar_grupales,revisar_manual] [--max 500]

Crea _reportes/revisar.html. Se abre con doble clic en el navegador (funciona sin internet).
Por cada foto dudosa hay botones: Familia / Iglesia y eventos / Dejar en revisión.
Al terminar, el botón "Guardar correcciones" descarga correcciones.csv: ponlo en la carpeta de
reportes y plan.py lo usa para corregir los destinos.
"""
import argparse
import base64
import html
import json
import os

import cv2

from caras import leer_imagen
from comun import leer_csv


def miniatura(ruta, lado=260):
    img = leer_imagen(ruta, lado)
    if img is None:
        return ""
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 70])
    return "data:image/jpeg;base64," + base64.b64encode(buf).decode() if ok else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reportes", default="_reportes")
    ap.add_argument("--incluir", default="revisar_grupales,revisar_manual")
    ap.add_argument("--max", type=int, default=500)
    a = ap.parse_args()
    incluir = set(a.incluir.split(","))

    items = []
    fotos_csv = os.path.join(a.reportes, "fotos.csv")
    if os.path.exists(fotos_csv):
        for f in leer_csv(fotos_csv):
            if f["destino"] in incluir and len(items) < a.max:
                items.append({"ruta": f["ruta"], "info": f"{f['rostros']} caras {f['personas']}".strip(),
                              "img": miniatura(f["ruta"]), "actual": f["destino"]})
    if not items:
        raise SystemExit("No hay fotos dudosas para revisar.")

    datos = json.dumps([{"ruta": i["ruta"], "actual": i["actual"]} for i in items], ensure_ascii=False)
    tarjetas = "\n".join(
        f'<div class="t" id="t{k}"><img src="{i["img"]}" alt=""><p>{html.escape(os.path.basename(i["ruta"]))}'
        f'<br><small>{html.escape(i["info"])}</small></p>'
        f'<button onclick="m({k},\'familia_confirmada\')">Familia</button>'
        f'<button onclick="m({k},\'iglesia_y_eventos\')">Iglesia y eventos</button>'
        f'<button onclick="m({k},\'{i["actual"]}\')">Dejar</button></div>'
        for k, i in enumerate(items))
    pagina = f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Revisar fotos</title>
<style>body{{font-family:system-ui,sans-serif;margin:16px;background:#f4f4f2;color:#222}}
h1{{font-size:20px}}#g{{display:flex;flex-wrap:wrap;gap:12px}}
.t{{background:#fff;border:3px solid #ddd;border-radius:8px;padding:8px;width:270px}}
.t img{{width:100%;height:200px;object-fit:contain;background:#eee}}.t p{{margin:6px 0;font-size:13px;word-break:break-all}}
.t button{{margin:2px;padding:6px 8px;border:1px solid #999;border-radius:5px;background:#fafafa;cursor:pointer}}
.familia_confirmada{{border-color:#2e8b57}}.iglesia_y_eventos{{border-color:#3465a4}}
#guardar{{position:sticky;top:0;padding:10px 16px;font-size:16px;background:#222;color:#fff;border:0;border-radius:6px}}</style>
<h1>Fotos dudosas: {len(items)}</h1>
<p>Marca cada foto. Verde = familia, azul = iglesia y eventos. Luego pulsa Guardar y pon el archivo en la carpeta de reportes.</p>
<button id="guardar" onclick="g()">Guardar correcciones</button> <span id="c">0 marcadas</span>
<div id="g">{tarjetas}</div>
<script>const d={datos};const r={{}};
function m(k,v){{r[k]=v;const t=document.getElementById('t'+k);t.className='t '+v;
document.getElementById('c').textContent=Object.keys(r).length+' marcadas';}}
function g(){{let s='ruta,destino\\n';for(const k in r){{s+='"'+d[k].ruta.replace(/"/g,'""')+'",'+r[k]+'\\n';}}
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{{type:'text/csv'}}));
a.download='correcciones.csv';a.click();}}</script></html>"""
    salida = os.path.join(a.reportes, "revisar.html")
    with open(salida, "w", encoding="utf-8") as f:
        f.write(pagina)
    print(f"Pantalla de revisión con {len(items)} fotos -> {salida} (abrir con doble clic)")


if __name__ == "__main__":
    main()
