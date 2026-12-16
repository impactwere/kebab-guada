// Panel de demostración de punta a punta, sin red: el panel cambia el precio del kebab solo y oculta un plato, guarda,
// y la web (en otra pestaña del mismo navegador) lo enseña al momento; «Ver la original» lo deshace.
//   python pruebas/servidor.py . 8795   y   CHROME=<chrome.exe> node pruebas/panel-demo.mjs [http://127.0.0.1:8795] [carpeta-capturas]
import fs from 'node:fs';
import { navegador, espera } from './barrido.mjs';
const base = (process.argv[2] || 'http://127.0.0.1:8795').replace(/\/$/, '');
const cap = process.argv[3] || null; if (cap) fs.mkdirSync(cap, { recursive: true });
let ok = 0; const mal = [];
const comprueba = (c, t) => { if (c) { ok++; console.log('  ✓', t); } else { mal.push(t); console.log('  ✗', t); } };
const b = await navegador();
const ctx = await b.createBrowserContext();
const web = await ctx.newPage(); const panel = await ctx.newPage();
const errores = []; for (const p of [web, panel]) { p.on('pageerror', (e) => errores.push(e.message)); p.on('dialog', (d) => d.accept()); }
await web.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
await panel.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true });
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
if (cap) await web.screenshot({ path: `${cap}/web-1.png` });
// recargar la web: sigue el precio nuevo; «Ver la original» lo deshace
await web.reload({ waitUntil: 'load' }); await espera(600);
comprueba((await precioWeb() || '').startsWith('4,50'), 'tras recargar sigue el precio del panel');
await Promise.all([web.waitForNavigation({ waitUntil: 'load', timeout: 8000 }).catch(() => {}), web.$eval('#aviso-demo button', (e) => e.click())]); await espera(600);
comprueba((await precioWeb()) === antes, `«Ver la original» vuelve al precio de siempre (${await precioWeb()})`);
comprueba(!errores.length, `sin errores de JavaScript ${errores.join(' | ')}`);
await b.close();
console.log(`\n${ok} bien, ${mal.length} mal`);
process.exit(mal.length ? 1 : 0);
