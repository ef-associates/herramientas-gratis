"""Graba un tutorial de pantalla de una app web, escena por escena, con narración Piper.
Uso: python grabar.py guion.json salida.mp4
guion.json: {"url": "...", "ancho": 390, "alto": 844, "voz": "ruta/es_MX-claude-high.onnx",
  "escenas": [{"texto": "lo que dice la voz", "pasos": [["click","selector"],["fill","selector","texto"],["goto","url"],["wait",1500],["scroll",600]]}]}
Todo corre local: Playwright graba, Piper narra, FFmpeg une. No sube nada a internet salvo abrir la app.
"""
import json, subprocess, sys, tempfile, wave, os, glob
from playwright.sync_api import sync_playwright

def dur(wav):
    with wave.open(wav) as w: return w.getnframes() / w.getframerate()

def main(guion, salida):
    g = json.load(open(guion, encoding="utf-8")); tmp = tempfile.mkdtemp()
    audios = []
    for i, e in enumerate(g["escenas"]):
        wav = f"{tmp}/a{i:02d}.wav"
        subprocess.run([sys.executable, "-m", "piper", "-m", g["voz"], "-f", wav], input=e["texto"].encode(), check=True, capture_output=True)
        audios.append(wav)
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(record_video_dir=tmp, viewport={"width": g.get("ancho", 390), "height": g.get("alto", 844)}, record_video_size={"width": g.get("ancho", 390), "height": g.get("alto", 844)})
        pg = c.new_page(); pg.goto(g["url"]); pg.wait_for_timeout(1500)
        for e, wav in zip(g["escenas"], audios):
            for paso in e.get("pasos", []):
                k = paso[0]
                if k == "click": pg.click(paso[1])
                elif k == "fill": pg.fill(paso[1], paso[2])
                elif k == "goto": pg.goto(paso[1])
                elif k == "wait": pg.wait_for_timeout(paso[1])
                elif k == "scroll": pg.mouse.wheel(0, paso[1])
            pg.wait_for_timeout(int(dur(wav) * 1000) + 400)
        c.close(); b.close()
    video = glob.glob(f"{tmp}/*.webm")[0]
    lista = f"{tmp}/l.txt"; open(lista, "w").write("".join(f"file '{a}'\nduration {dur(a)+0.4:.2f}\n" for a in audios))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, f"{tmp}/voz.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.5", "-i", video, "-i", f"{tmp}/voz.wav", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", salida], check=True)
    print(salida)

if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
