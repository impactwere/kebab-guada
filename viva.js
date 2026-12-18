/* Kebab Guada · carta en vivo (sale de la de Kebab San Roque). La página ya trae la carta de ficha.json (construir.py).
   Si el panel de gestión ha guardado otra, se vuelven a pintar los kebabs, la carta y los precios sueltos con ella antes de
   arrancar carta.js y asistente.js (que leen window.FICHA):
   - demostración: lo que guardó el panel de demo en ESTE navegador (localStorage «kg-demo»); si cambia en otra pestaña, se repinta;
   - local de verdad: Supabase (conexion.js con url y clave «anon»), igual que San Roque.
   Todo lo que llega se valida y se escapa antes de pintarlo (W0006). */
(() => {
  'use strict';
  const C = window.KG_CONEXION || {};
  const F = window.FICHA;
  const RAIZ_FOTOS = C.url ? `${C.url}/storage/v1/object/public/fotos/` : null;
  window.KG_FOTO = (f) => (!f ? 'img/icono.svg' : /^(https:\/\/|data:image\/)/.test(f) ? f : `img/${f}.webp`);
  const ORIGINAL = F ? JSON.parse(JSON.stringify({ secciones: F.secciones, extras: F.extras, horario: F.horario })) : null;

  let arrancado = false;
  const arranca = () => {
    if (arrancado) return; arrancado = true;
    for (const src of ['carta.js', 'asistente.js']) { const s = document.createElement('script'); s.src = src; s.async = false; document.body.append(s); }
  };
  if (!F) { arranca(); return; }

  const euros = (x) => `${x.toFixed(2).replace('.', ',')} €`;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const ico = (n, c = 'ico') => `<svg class="${c}" aria-hidden="true"><use href="img/iconos.svg#${n}"/></svg>`;
  const ID = /^[a-z0-9-]{1,60}$/;
  const num = (x) => typeof x === 'number' && Number.isFinite(x) && x >= 0 && x < 1000;
  const txt = (x, max = 600) => typeof x === 'string' && x.length <= max;

  // ------------------------------------------------------------ validar lo que llega (lo raro se quita, no se pinta)
  function limpia(d) {
    if (!d || !Array.isArray(d.secciones) || !d.secciones.length) return null;
    const fotoOk = (f) => typeof f === 'string' && (/^fotos\/[a-z0-9-]{1,60}$/.test(f)
      || (RAIZ_FOTOS && f.startsWith(RAIZ_FOTOS) && /^[\w./-]+$/.test(f.slice(RAIZ_FOTOS.length)))
      || (/^data:image\/(webp|jpeg);base64,[A-Za-z0-9+/=]+$/.test(f) && f.length < 400000));
    const lista = (l, max) => (Array.isArray(l) ? l.filter((x) => txt(x, 120)).slice(0, max) : undefined);
    const secciones = [];
    for (const s of d.secciones) {
      const orig = ORIGINAL.secciones.find((x) => x.id === s?.id);
      if (!orig || !Array.isArray(s.platos)) continue;
      const platos = [];
      for (const p of s.platos.slice(0, 80)) {
        if (!p || !ID.test(p.id) || !txt(p.nombre, 80) || !p.nombre.trim() || !num(p.precio) || p.precio <= 0 || p.oculto) continue;
        const q = { id: p.id, nombre: p.nombre, precio: p.precio };
        if (num(p.precioAntes) && p.precioAntes > p.precio) q.precioAntes = p.precioAntes;
        if (fotoOk(p.foto)) { q.foto = p.foto; q.fotoW = num(p.fotoW) ? p.fotoW : 720; q.fotoH = num(p.fotoH) ? p.fotoH : 720; }
        for (const k of ['lleva', 'desc', 'gancho']) if (txt(p[k]) && p[k].trim()) q[k] = p[k];
        for (const k of ['claves', 'ingredientes', 'carnes']) { const l = lista(p[k], 30); if (l && l.length) q[k] = l; }
        if (Array.isArray(p.alergenos)) q.alergenos = (lista(p.alergenos, 14) || []).filter((x) => F.alergenos[x]);
        q.etiquetas = (lista(p.etiquetas, 1) || []).filter((x) => F.etiquetas[x]);
        if (typeof p.conExtras === 'boolean') q.conExtras = p.conExtras;
        if (Array.isArray(p.variantes)) q.variantes = p.variantes.filter((v) => v && txt(v.nombre, 60) && v.nombre.trim() && num(v.precio) && v.precio > 0).slice(0, 6).map((v) => ({ nombre: v.nombre, precio: v.precio, claves: lista(v.claves, 10) || [] }));
        if (!q.claves) q.claves = [q.nombre.toLowerCase()];
        platos.push(q);
      }
      secciones.push({ ...orig, platos });
    }
    if (!secciones.length) return null;
    const extras = Array.isArray(d.extras) ? d.extras.filter((x) => x && ID.test(x.id) && txt(x.nombre, 60) && x.nombre.trim() && num(x.precio))
      .map((x) => ({ ...(ORIGINAL.extras.find((y) => y.id === x.id) || {}), id: x.id, nombre: x.nombre, precio: x.precio })) : ORIGINAL.extras;
    return { secciones, extras, horario: ORIGINAL.horario };
  }

  // ------------------------------------------------------------ pintar (lo mismo que construir.py)
  const TONOS = { oferta: '#e8590c', picante: '#d92b1f', sincarne: '#3d8b3d', estrella: '#e09b00', nuevo: '#963b1d', precio: '#2b8a4c', hambre: '#e8590c', compartir: '#d07a0a' };
  const TONO_SEC = { kebab: '#a84423', durum: '#506025', menus: '#a84423', raciones: '#c7780f' };
  const tono = (p, sec) => TONOS[(p.etiquetas || []).find((x) => TONOS[x])] || TONO_SEC[sec] || '#a84423';
  const etiquetas = (p) => (p.etiquetas || []).map((x) => { const t = F.etiquetas[x]; return `<span class="etq etq-${x}">${ico(`et-${t.ico}`)}${esc(t.txt)}</span>`; }).join('');
  const precio = (p) => (p.precioAntes ? `<s class="antes"><span class="sr">Antes </span>${euros(p.precioAntes)}</s>` : '') + euros(p.precio);
  function plato(p) {
    const et = etiquetas(p);
    const foto = p.foto ? `<div class="plato-foto"><img src="${esc(window.KG_FOTO(p.foto))}" alt="" width="${p.fotoW || 720}" height="${p.fotoH || 720}" loading="lazy" decoding="async">${et ? `<div class="etqs">${et}</div>` : ''}<span class="plato-mas" aria-hidden="true">${ico('in-ver')}</span></div>` : '';
    const v = (p.variantes || []).map((x) => `<small>${esc(x.nombre)} ${euros(x.precio)}</small>`).join('');
    return `<article class="plato" id="p-${esc(p.id)}" style="--tono:${p.tono}">${foto}<div class="plato-txt">${!p.foto && et ? `<div class="etqs">${et}</div>` : ''}<h4><span><button type="button" class="abre" data-abre="${esc(p.id)}">${esc(p.nombre)}</button></span></h4>${p.lleva ? `<p>${esc(p.lleva)}</p>` : ''}</div>`
      + `<span class="pr">${precio(p)}${v}</span></article>`;
  }
  const hueco = () => `<div class="plato-asis"><span class="plato-asis-ico">${ico('in-chat')}</span><h4>¿No sabes cuál elegir?</h4><p>El asistente te compara dos menús o te busca algo según lo que quieras gastar.</p>`
    + '<button type="button" class="btn" data-asis="¿Qué menú me recomiendas?">Preguntar<span class="solo-pc"> al asistente</span></button></div>';
  function carta() {
    const partes = F.secciones.filter((s) => s.id !== 'kebab').map((s) => `<div class="bloque" id="b-${s.id}"><div class="bloque-cab"><h3>${esc(s.titulo)}</h3><p>${esc(s.nota || '')}</p></div>`
      + `<div class="platos">${s.platos.map(plato).join('')}${s.id === 'menus' ? hueco() : ''}</div></div>`);
    const exIco = { 'solo-carne': 'ex-carne', 'extra-carne': 'ex-carne', 'doble-carne': 'ex-doble', 'dos-salsas': 'ex-salsa' };
    const extras = F.extras.map((x) => `<div class="extra" id="p-${esc(x.id)}"><span>${ico(exIco[x.id] || 'in-mas')}${esc(x.nombre)}</span><span class="pr">+${euros(x.precio)}</span></div>`).join('');
    partes.push(`<div class="bloque" id="b-extras"><div class="bloque-cab"><h3>Extras</h3><p>Extras de muestra: disponibilidad y suplementos por confirmar.</p></div><div class="extras">${extras}</div><p class="salsa"><span aria-hidden="true">🥫</span>${esc(F.salsa)}</p></div>`);
    return partes.join('\n');
  }
  function kebabs() {
    return F.secciones.filter((s) => s.id === 'kebab' || s.id === 'durum').flatMap((s) => s.platos).map((p) => `<button type="button" class="fila" id="${p.id.startsWith('kebab-') ? 'p-' : 'lista-'}${esc(p.id)}" data-abre="${esc(p.id)}">`
      + `${p.foto ? `<img src="${esc(window.KG_FOTO(p.foto))}" alt="" width="44" height="44" loading="lazy" decoding="async">` : ''}<span class="fila-n">${esc(p.nombre)}${etiquetas(p)}</span><span class="puntos" aria-hidden="true"></span><span class="pr">${precio(p)}</span></button>`).join('');
  }
  function entre(marca, html) {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT);
    let ini = null, fin = null;
    while (w.nextNode()) { const v = w.currentNode.nodeValue.trim(); if (v === `${marca}:inicio`) ini = w.currentNode; else if (v === `${marca}:fin`) fin = w.currentNode; }
    if (!ini || !fin || ini.parentNode !== fin.parentNode) return;
    while (ini.nextSibling && ini.nextSibling !== fin) ini.nextSibling.remove();
    const r = document.createRange(); r.selectNode(fin); fin.before(r.createContextualFragment(html));
  }
  const fmt = (x, f) => (f === 'n' ? euros(x).replace(' €', '') : f === 'e' ? euros(x).replace(' ', '') : euros(x));
  function sueltos() {
    const P = (id) => F.secciones.flatMap((s) => s.platos).find((x) => x.id === id);
    const sec = (id) => (F.secciones.find((s) => s.id === id) || { platos: [] }).platos;
    document.querySelectorAll('[data-pr]').forEach((e) => { const p = P(e.dataset.pr); e.toggleAttribute('data-falta', !p); if (p) e.textContent = fmt(p.precio, e.dataset.fmt); });
    document.querySelectorAll('[data-desde]').forEach((e) => { const l = sec(e.dataset.desde); e.toggleAttribute('data-falta', !l.length); if (l.length) e.textContent = fmt(Math.min(...l.map((x) => x.precio)), e.dataset.fmt); });
    document.querySelectorAll('[data-extra]').forEach((e) => { const x = F.extras.find((y) => y.id === e.dataset.extra); if (x) e.textContent = `+${euros(x.precio)}`; });
  }
  function aplica(d) {
    Object.assign(F, d);
    for (const s of F.secciones) for (const p of s.platos) p.tono = tono(p, s.id);
    entre('kebabs', kebabs()); entre('carta', carta()); sueltos();
    document.documentElement.dataset.carta = 'viva';
    document.dispatchEvent(new CustomEvent('kg:carta'));
  }

  // ------------------------------------------------------------ de dónde sale la carta
  const DEMO = 'kg-demo';
  const deDemo = () => { try { const e = JSON.parse(localStorage.getItem(DEMO) || 'null'); return e && e.carta ? e.carta.datos : null; } catch { return null; } };
  function avisoDemo(on) {
    let a = document.getElementById('aviso-demo');
    if (!on) { if (a) a.remove(); return; }
    if (a) return;
    a = document.createElement('div'); a.id = 'aviso-demo'; a.className = 'aviso-demo'; a.setAttribute('role', 'status');
    a.innerHTML = '<span>Carta de prueba en este navegador</span> <button type="button">Ver la original</button>';
    a.querySelector('button').addEventListener('click', () => { localStorage.removeItem(DEMO); location.reload(); });
    const aviso = document.querySelector('body > .aviso');
    if (aviso) aviso.after(a);
    else document.body.prepend(a);
  }
  if (!C.url || !C.clave) {
    const d = limpia(deDemo());
    if (d) { aplica(d); avisoDemo(true); }
    arranca();
    // el panel de demo guarda en otra pestaña: la web se repinta sola
    addEventListener('storage', (e) => {
      if (e.key !== DEMO && e.key !== null) return;
      const n = limpia(deDemo());
      if (n) { aplica(n); avisoDemo(true); } else { aplica(JSON.parse(JSON.stringify(ORIGINAL))); avisoDemo(false); }
    });
    return;
  }
  const ctl = new AbortController();
  const corte = setTimeout(() => ctl.abort(), 2500);
  fetch(`${C.url}/rest/v1/carta?id=eq.1&select=datos`, { headers: { apikey: C.clave, Authorization: `Bearer ${C.clave}` }, signal: ctl.signal, cache: 'no-store' })
    .then((r) => (r.ok ? r.json() : null))
    .then((filas) => { const d = limpia(filas && filas[0] && filas[0].datos); if (d) aplica(d); })
    .catch(() => {})
    .finally(() => { clearTimeout(corte); arranca(); });
})();
