// kit-n1: conector mínimo para la API oficial de Gemini Notebook (Google).
// Solo habla con notebook.googleapis.com. Sin dependencias, sin telemetría.
// Credencial: token OAuth en la variable de entorno GEMINI_NOTEBOOK_TOKEN.
// Opcional: GEMINI_NOTEBOOK_PROJECT (proyecto de Google Cloud para cuota).

const BASE = 'https://notebook.googleapis.com/v1';
const UPLOAD = 'https://notebook.googleapis.com/upload/v1';

function leerEnv(nombre) {
  const env = typeof process !== 'undefined' ? process.env : {};
  return env[nombre];
}

export function crearCliente(opciones = {}) {
  const token = opciones.token ?? leerEnv('GEMINI_NOTEBOOK_TOKEN');
  const proyecto = opciones.proyecto ?? leerEnv('GEMINI_NOTEBOOK_PROJECT');
  if (!token) throw new Error('Falta GEMINI_NOTEBOOK_TOKEN');

  function cabeceras(extra = {}) {
    const h = { Authorization: `Bearer ${token}`, ...extra };
    if (proyecto) h['x-goog-user-project'] = proyecto;
    return h;
  }

  async function pedir(url, init = {}, intento = 0) {
    const r = await fetch(url, init);
    if (r.status === 429 && intento < 4) {
      await esperar(1000 * 2 ** intento + Math.random() * 500);
      return pedir(url, init, intento + 1);
    }
    const texto = await r.text();
    const datos = texto ? JSON.parse(texto) : {};
    if (!r.ok) {
      const e = new Error(datos?.error?.message || `HTTP ${r.status}`);
      e.status = r.status;
      e.detalle = datos?.error;
      throw e;
    }
    return datos;
  }

  const json = (cuerpo) => ({
    headers: cabeceras({ 'Content-Type': 'application/json' }),
    body: JSON.stringify(cuerpo),
  });

  const id = (nombre) => String(nombre).replace(/^notebooks\//, '');

  return {
    // Cuadernos
    crearCuaderno: (titulo) =>
      pedir(`${BASE}/notebooks`, { method: 'POST', ...json({ display_name: titulo }) }),

    leerCuaderno: (cuaderno) =>
      pedir(`${BASE}/notebooks/${id(cuaderno)}`, { headers: cabeceras() }),

    listarCuadernos: ({ pageSize = 50, pageToken } = {}) => {
      const q = new URLSearchParams({ pageSize: String(pageSize) });
      if (pageToken) q.set('pageToken', pageToken);
      return pedir(`${BASE}/notebooks?${q}`, { headers: cabeceras() });
    },

    renombrarCuaderno: (cuaderno, titulo) =>
      pedir(`${BASE}/notebooks/${id(cuaderno)}?updateMask=displayName`, {
        method: 'PATCH',
        ...json({ display_name: titulo }),
      }),

    // Fuentes
    agregarTexto: (cuaderno, contenido, { titulo, markdown = false } = {}) =>
      pedir(`${BASE}/notebooks/${id(cuaderno)}/sources`, {
        method: 'POST',
        ...json({
          display_name: titulo,
          mime_type: markdown ? 'text/markdown' : 'text/plain',
          text_content: { content: contenido },
        }),
      }),

    agregarEnlace: (cuaderno, url, { titulo } = {}) =>
      pedir(`${BASE}/notebooks/${id(cuaderno)}/sources`, {
        method: 'POST',
        ...json({ display_name: titulo, web_content: { url } }),
      }),

    // datos: Buffer, Uint8Array, ArrayBuffer o Blob con el PDF
    agregarPdf: async (cuaderno, datos, { titulo = 'documento.pdf' } = {}) => {
      const limite = 'kitn1' + Math.random().toString(36).slice(2);
      const meta = JSON.stringify({ source: { displayName: titulo } });
      const bytes = datos instanceof Blob ? new Uint8Array(await datos.arrayBuffer()) : new Uint8Array(datos);
      const cuerpo = new Blob([
        `--${limite}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n${meta}\r\n`,
        `--${limite}\r\nContent-Type: application/pdf\r\n\r\n`,
        bytes,
        `\r\n--${limite}--`,
      ]);
      return pedir(`${UPLOAD}/notebooks/${id(cuaderno)}/sources:upload?uploadType=multipart`, {
        method: 'POST',
        headers: cabeceras({ 'Content-Type': `multipart/related; boundary=${limite}` }),
        body: cuerpo,
      });
    },

    leerFuente: (nombreFuente) =>
      pedir(`${BASE}/${nombreFuente}`, { headers: cabeceras() }),

    listarFuentes: (cuaderno, { pageSize = 50, pageToken } = {}) => {
      const q = new URLSearchParams({ pageSize: String(pageSize) });
      if (pageToken) q.set('pageToken', pageToken);
      return pedir(`${BASE}/notebooks/${id(cuaderno)}/sources?${q}`, { headers: cabeceras() });
    },

    // Espera a que la fuente quede ACTIVE o FAILED (Google procesa en segundo plano)
    esperarFuente: async function (nombreFuente, { maxMs = 120000 } = {}) {
      let espera = 2000;
      const fin = Date.now() + maxMs;
      while (Date.now() < fin) {
        const f = await this.leerFuente(nombreFuente);
        if (f.state === 'ACTIVE' || f.state === 'FAILED') return f;
        await esperar(espera);
        espera = Math.min(espera * 1.5, 10000);
      }
      throw new Error('Tiempo agotado esperando la fuente');
    },
  };
}

function esperar(ms) {
  return new Promise((r) => setTimeout(r, ms));
}
