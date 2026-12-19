// Pruebas del asistente real en Node, sin navegador, red ni dependencias.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const F = JSON.parse(fs.readFileSync(new URL('../ficha.json', import.meta.url), 'utf8'));
const document = { querySelector: () => null, querySelectorAll: () => [] };
const context = { window: { FICHA: F }, document, Intl, Date, console };
vm.runInNewContext(fs.readFileSync(new URL('../asistente.js', import.meta.url), 'utf8'), context);
const responde = context.window.__asistenteGuada;
const casos = [
  ['hola', [/Kebab Guada/, /asistente automático/]],
  ['quiero hablar con una persona', [/persona/, /949 41 06 62/, /automático/]],
  ['pasame con el encargado', [/949 41 06 62/]],
  ['no quiero un bot', [/949 41 06 62/]],
  ['somos 4 personas', [/Menú Familiar/]],
  ['qué kebab me recomiendas', [/Kebab solo/, /5,00/, /queso/, /orientativos/]],
  ['cuánto cuesta el menú Guada', [/24,99/, /3 kebabs/, /2 durums/, /2 L/, /orientativos/]],
  ['tenéis falafel', [/falafel/i, /6,50/]],
  ['opciones sin carne', [/Kebab vegetal/, /Kebab de falafel/, /Plato de falafel/]],
  ['horario', [/por confirmar/, /llama antes de ir/, /949 41 06 62/]],
  ['abris el domingo', [/por confirmar/]],
  ['dónde estáis', [/Calle Zaragoza, 15/, /19005/, /por confirmar/]],
  ['teléfono', [/949 41 06 62/, /por confirmar/]],
  ['2 menus kebab', [/15,00/, /7,50/]],
  ['durum con doble carne', [/6,00/, /2,00/, /8,00/, /muestra|confirmar/]],
  ['menú hamburguesa', [/7,99/]],
  ['hamburguesa doble', [/6,00/]],
  ['pizza turca doble', [/7,50/]],
  ['precio gambas gabardina 9', [/6,50/]],
  ['calamares 7', [/5,50/]],
  ['soy celiaco', [/no tengo/i, /local/i]],
  ['alérgenos del durum', [/orientativa/, /sin datos/, /pregúntalo/]],
  ['somos 4 personas', [/Menú Familiar/, /20,99/]],
  ['somos 2 personas', [/Menú para 2/, /13,00/]],
  ['qué lleva el menú Guada', [/3 kebabs/, /2 durums/]],
  ['quiero pedir un kebab', [/solo informativa/, /no se hacen pedidos/]],
  ['extras', [/muestra/, /confirmar/]],
  ['refresco lata', [/1,80/]],
  ['baklava', [/1,50/]],
  ['ofertas', [/Menú Familiar/, /Menú Guada/]],
];
let fallos = 0;
for (const [q, esperados] of casos) {
  try {
    const r = responde(q);
    for (const re of esperados) assert.match(r.texto, re);
    assert.doesNotMatch(r.texto, /undefined|NaN|Abierto ahora|Cerrado ahora|12:30|23:30/);
    for (const c of r.cards || []) assert.ok(F.secciones.flatMap(s => s.platos).some(p => p.id === c.id));
    console.log(`OK ${q}`);
  } catch (e) { fallos++; console.error(`FALLO ${q}: ${e.message}`); }
}
for (const p of F.secciones.flatMap(s => s.platos)) {
  try { assert.match(responde(`precio ${p.nombre}`).texto, new RegExp(p.precio.toFixed(2).replace('.', ','))); }
  catch(e) { fallos++; console.error(`FALLO precio de ${p.nombre}: ${e.message}`); }
}
assert.equal(context.window.__estadoGuada().abierto, null);
console.log(`${casos.length + F.secciones.flatMap(s => s.platos).length} casos; ${fallos} fallos`);
process.exitCode = fallos ? 1 : 0;
