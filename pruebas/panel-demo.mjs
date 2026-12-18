// Panel de demostración de punta a punta, sin red: el panel cambia el precio del kebab solo y oculta un plato, guarda,
// y la web (en otra pestaña del mismo navegador) lo enseña al momento; «Ver la original» lo deshace.
//   python pruebas/servidor.py . 8795   y   CHROME=<chrome.exe> node pruebas/panel-demo.mjs [http://127.0.0.1:8795] [carpeta-capturas]
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import { navegador, espera } from './barrido.mjs';
const base = (process.argv[2] || 'http://127.0.0.1:8795').replace(/\/$/, '');
const cap = process.argv[3] || null; if (cap) fs.mkdirSync(cap, { recursive: true });
let ok = 0; const mal = [];
const comprueba = (c, t) => { if (c) { ok++; console.log('  ✓', t); } else { mal.push(t); console.log('  ✗', t); } };
const b = await navegador();
const ctx = await b.createBrowserContext();
const ancho = Number(process.env.ANCHO || 390);
const web = await ctx.newPage(); const panel = await ctx.newPage();
const errores = []; for (const p of [web, panel]) { p.on('pageerror', (e) => errores.push(e.message)); p.on('dialog', (d) => d.accept()); }
await web.setViewport({ width: ancho, height: ancho <= 320 ? 640 : 844, isMobile: true, hasTouch: true });
await panel.setViewport({ width: ancho, height: ancho <= 320 ? 640 : 844, isMobile: true, hasTouch: true });
for (const p of [web, panel]) {
  await p.setRequestInterception(true);
  p.on('request', (r) => {
    const u = new URL(r.url());
    if (['data:', 'blob:'].includes(u.protocol) || (u.origin === new URL(base).origin && r.method() === 'GET')) return r.continue();
    return r.abort();
  });
}
await web.goto(`${base}/`, { waitUntil: 'load' }); await espera(600);
const precioWeb = () => web.$eval('#p-kebab-solo .pr', (e) => e.textContent.trim()).catch(() => null);
const antes = await precioWeb();
comprueba(!!antes, `la web enseña el kebab solo (${antes})`);

await panel.goto(`${base}/panel/`, { waitUntil: 'load' }); await espera(800);
comprueba(await panel.$eval('#v-editor', (e) => !e.hidden).catch(() => false), 'el panel de demo entra directo al editor');
comprueba(await panel.$('.demo-franja') !== null, 'el panel avisa de que es una demostración');
if (cap) await panel.screenshot({ path: `${cap}/panel-1.png` });
// editar el kebab solo
await panel.click('[data-edita="0.0"]'); await espera(400);
await panel.$eval('#p-precio', (e) => { e.value = '4,50'; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); });
if (cap) await panel.screenshot({ path: `${cap}/panel-2.png` });
const hecho = await panel.$$eval('dialog[open] button', (bs) => { const x = bs.find((y) => /hecho|guardar cambios|aceptar/i.test(y.textContent)); if (x) { x.click(); return x.textContent.trim(); } return null; });
comprueba(!!hecho, `se cierra la ficha del plato («${hecho}»)`);
await espera(300);
await panel.click('#b-guardar'); await espera(800);
const estado = await panel.$eval('#estado', (e) => e.textContent);
comprueba(/Guardado/.test(estado), `guardar y publicar: «${estado}»`);
await espera(600);
const despues = await precioWeb();
comprueba(despues && despues.startsWith('4,50'), `la web cambia sola el precio (${despues})`);
comprueba(await web.$('#aviso-demo') !== null, 'la web avisa de que la carta viene del panel de demo');
comprueba(await web.evaluate(() => document.querySelector('#aviso-demo').getBoundingClientRect().bottom <= document.querySelector('.portada').getBoundingClientRect().top), 'el aviso deja libres los botones de portada');
if (cap) await web.screenshot({ path: `${cap}/web-1.png` });
// recargar la web: sigue el precio nuevo; «Ver la original» lo deshace
await web.reload({ waitUntil: 'load' }); await espera(600);
comprueba((await precioWeb() || '').startsWith('4,50'), 'tras recargar sigue el precio del panel');
await Promise.all([web.waitForNavigation({ waitUntil: 'load', timeout: 8000 }).catch(() => {}), web.$eval('#aviso-demo button', (e) => e.click())]); await espera(600);
comprueba((await precioWeb()) === antes, `«Ver la original» vuelve al precio de siempre (${await precioWeb()})`);
// Crear un plato, elegir una foto local y comprobar el resultado en otra pestaña.
const sinDesborde = () => panel.evaluate(() => document.documentElement.scrollWidth <= screen.width && innerWidth <= screen.width);
comprueba(await sinDesborde(), `el panel cabe en ${ancho} px`);
const editar = '[data-nuevo="0"]';
await panel.tap(editar);
await panel.waitForSelector('#d-plato[open]');
comprueba(await panel.$eval('#dp-titulo', (e) => /Nuevo plato.*Kebab/i.test(e.innerText)), 'la ficha identifica la sección');
const hechoBtn = '#f-plato button[type=submit]';
await panel.tap(hechoBtn);
comprueba(await panel.$eval('#m-plato', (el) => !!el.innerText && el.getBoundingClientRect().bottom <= innerHeight), 'el error de nombre se ve sobre el pie');
await panel.type('#p-nombre', 'Kebab de prueba');
await panel.type('#p-precio', '6,25');
const entrada = await panel.$('#p-foto');
await entrada.uploadFile(fileURLToPath(new URL('../img/carta/menu-kebab.webp', import.meta.url)));
await panel.waitForFunction(() => /Foto lista/.test(document.querySelector('#m-foto').textContent), { timeout: 8000 });
comprueba(await sinDesborde(), 'la foto y su aviso no ensanchan la ficha');
if (cap) await panel.screenshot({path: `${cap}/nuevo.png`});
const publicar = async () => {
  await panel.tap(hechoBtn);
  await panel.waitForSelector('#d-plato:not([open])');
  await panel.tap('#b-guardar');
  await panel.waitForFunction(() => /Guardado a las/.test(document.querySelector('#estado').innerText), {timeout: 5000});
};
await publicar();
const nuevo = '[data-abre="kebab-de-prueba"]';
await web.waitForSelector(nuevo, {timeout: 5000});
comprueba(await web.$eval(nuevo, (e) => e.innerText.includes('6,25')), 'el plato nuevo sale en la carta con su precio');
await web.bringToFront();
await web.$eval(nuevo + ' img', (e) => { e.loading = 'eager'; e.scrollIntoView({block:'center', behavior:'instant'}); });
await web.waitForFunction((s) => document.querySelector(s)?.complete, {timeout: 5000}, nuevo + ' img');
await panel.bringToFront();
comprueba(await web.$eval(nuevo + ' img', (e) => e.src.startsWith('data:image/') && e.naturalWidth === 420), 'la foto se ve y se guarda reducida');
const fila = await panel.evaluate(() => [...document.querySelectorAll('[data-edita]')].find((e) => e.innerText.includes('Kebab de prueba')).dataset.edita);
const plato = `[data-edita="${fila}"]`;
await panel.$eval(plato, (e) => e.scrollIntoView({block:'center',behavior:'instant'}));
await panel.tap(plato);
await panel.waitForSelector('#d-plato[open]');
await panel.$eval('#p-visible', (e) => e.scrollIntoView({block:'center',behavior:'instant'}));
await panel.tap('#p-visible');
await publicar();
await web.waitForSelector(nuevo, {hidden:true,timeout:5000});
comprueba(await panel.$eval(plato, (e) => e.innerText.includes('Oculto')), 'se puede ocultar un agotado sin borrarlo');
comprueba(!await web.$(nuevo), 'el plato oculto desaparece de la web');
await panel.evaluate(() => scrollTo({top:0,behavior:'instant'}));
await Promise.all([panel.waitForNavigation({waitUntil:'load'}), panel.tap('#demo-reset')]);
await web.waitForSelector('#aviso-demo', {hidden:true,timeout:5000});
comprueba(await panel.evaluate(() => !localStorage.getItem('kg-demo') && !document.body.innerText.includes('Kebab de prueba')), 'restaurar desde el panel borra solo la carta de prueba');
comprueba(await precioWeb() === antes, 'la web abierta recupera la carta original');
comprueba(!errores.length, `sin errores de JavaScript ${errores.join(' | ')}`);
await b.close();
console.log(`\n${ok} bien, ${mal.length} mal`);
process.exit(mal.length ? 1 : 0);
