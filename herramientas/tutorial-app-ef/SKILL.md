---
name: tutorial-app-ef
description: Hacer un video tutorial de pantalla de una app o web de E&F, con narración y sin tocar la PC del titular. Usar cuando pidan un tutorial, demo, recorrido o video explicativo de una app.
---

# Tutorial de app E&F

1. Recorrer la app y escribir el guion: escenas cortas, cada una con lo que dice la voz y los pasos en pantalla (clic, escribir, ir a, esperar, bajar).
2. Armar guion.json (formato en grabar.py) y correr `python grabar.py guion.json tutorial.mp4`.
   Necesita: pip playwright + `python -m playwright install chromium`, piper-tts, ffmpeg, y la voz es_MX-claude-high.onnx (en la PC del titular está en C:\Users\prkok\.piper\models).
3. Vertical 390x844 para redes; 1280x720 para YouTube y la web.
4. Voz mejor: la de ElevenLabs desde OpenMontage, o el voiceover de vidIQ (de pago con créditos).
5. Antes de grabar, usar una cuenta de prueba: nunca mostrar datos, claves ni correos reales.
6. Lo terminado y listo para vender va a la carpeta de Drive de su línea.
