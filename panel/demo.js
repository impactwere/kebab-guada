/* Kebab Guada · panel en modo DEMOSTRACIÓN. Imita las pocas llamadas de Supabase que usa panel.js y guarda la carta en el
   almacenamiento de ESTE navegador (localStorage «kg-demo»). La web (viva.js) lee lo mismo y se actualiza al momento, también
   en otra pestaña abierta. No hay servidor, ni cuentas, ni datos de nadie: cada navegador tiene su propia carta de prueba.
   Para el local de verdad se cambia este archivo por supabase.js (ver PANEL.md). */
(() => {
  'use strict';
  const CLAVE = 'kg-demo';
  const E = () => { try { return JSON.parse(localStorage.getItem(CLAVE) || '{}'); } catch { return {}; } };
  const G = (e) => {
    try { localStorage.setItem(CLAVE, JSON.stringify(e)); return true; } catch { return false; } // lleno (muchas fotos)
  };
  const r = (data, error = null) => Promise.resolve({ data, error });
  const F = window.FICHA || {};
  const base = () => JSON.parse(JSON.stringify({ secciones: F.secciones || [], extras: F.extras || [], etiquetas: F.etiquetas || {}, horario: F.horario || [] }));
  const fotos = new Map(); // nombre → dataURL, para getPublicUrl (que es síncrono)
  window.KG_DEMO = true;
  document.documentElement.classList.add('demo');
  window.KG_CONEXION = { url: 'demo', clave: 'demo' };

  window.supabase = { createClient: () => {
    const sesion = { user: { email: 'demostración' } };
    const auth = {
      signInWithPassword: () => r({ session: sesion }),
      getSession: () => r({ session: sesion }),
      getUser: () => r({ user: sesion.user }),
      signOut: () => r({}),
      resetPasswordForEmail: () => r({}),
      updateUser: () => r({}),
      onAuthStateChange: () => ({ data: { subscription: { unsubscribe() {} } } }),
      mfa: {
        getAuthenticatorAssuranceLevel: () => r({ currentLevel: 'aal2', nextLevel: 'aal2' }),
        listFactors: () => r({ totp: [{ id: 'demo', status: 'verified' }], all: [{ id: 'demo', status: 'verified' }] }),
        unenroll: () => r({}), enroll: () => r({}), challengeAndVerify: () => r({}),
      },
    };
    const q = (tabla) => {
      const st = { op: 'select' };
      const fin = () => {
        const e = E();
        if (tabla === 'carta') {
          if (st.op === 'upsert') {
            const actualizado = new Date().toISOString();
            const previo = e.carta;
            const nuevo = { ...e, carta: { datos: st.fila.datos, actualizado } };
            if (previo) nuevo.hist = [{ n: (e.hist?.[0]?.n || 0) + 1, guardado: previo.actualizado, autor: 'demostración', datos: previo.datos }, ...(e.hist || [])].slice(0, 15);
            if (!G(nuevo)) { delete nuevo.hist; if (!G(nuevo)) return r(null, { message: 'No cabe: quita alguna foto' }); }
            return r({ actualizado });
          }
          return r(e.carta ? { datos: e.carta.datos, actualizado: e.carta.actualizado } : { datos: base(), actualizado: null });
        }
        if (tabla === 'carta_historial') return r(e.hist || []);
        return r(null);
      };
      const o = { select: () => o, eq: () => o, order: () => o, limit: () => fin(), maybeSingle: fin, single: fin, upsert: (fila) => { st.op = 'upsert'; st.fila = fila; return o; } };
      return o;
    };
    const aData = (blob) => new Promise((ok, mal) => { const fr = new FileReader(); fr.onload = () => ok(fr.result); fr.onerror = mal; fr.readAsDataURL(blob); });
    return {
      auth, from: q,
      rpc: (n) => r(n === 'es_admin'),
      storage: { from: () => ({
        upload: async (nombre, blob) => {
          // en la demo la foto va dentro de la carta: más pequeña para que quepa en el navegador
          const bmp = await createImageBitmap(blob); const L = 420;
          const cv = document.createElement('canvas'); cv.width = L; cv.height = L; cv.getContext('2d').drawImage(bmp, 0, 0, L, L); bmp.close();
          const chico = await new Promise((ok) => cv.toBlob(ok, 'image/webp', 0.78)) || blob;
          const url = await aData(chico);
          if (url.length >= 400000) return r(null, { message: 'Foto demasiado grande' });
          fotos.set(nombre, url);
          return r({ path: nombre });
        },
        getPublicUrl: (nombre) => {
          const publicUrl = fotos.get(nombre) || '';
          fotos.delete(nombre);
          return { data: { publicUrl } };
        },
      }) },
    };
  } };

  // franja de aviso y botón para volver a la carta original
  addEventListener('DOMContentLoaded', () => {
    const d = document.createElement('div'); d.className = 'demo-franja'; d.setAttribute('role', 'note');
    d.innerHTML = '<p><b>Demostración de ImpactWere.</b> Los cambios se guardan en este navegador. Usa datos inventados. <a href="https://impactwere.com/legal.html#almacenamiento-demos" target="_blank" rel="noopener">Privacidad y borrado</a>. <button type="button" id="demo-reset">Restaurar carta original</button></p>';
    document.body.prepend(d);
    d.querySelector('#demo-reset').addEventListener('click', () => {
      if (!confirm('¿Borrar los cambios de prueba y volver a la carta original?')) return;
      localStorage.removeItem(CLAVE); location.reload();
    });
  });
})();
