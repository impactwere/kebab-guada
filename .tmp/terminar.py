from pathlib import Path
import json,re
from PIL import Image
R=Path(__file__).resolve().parents[1]
def read(p):return (R/p).read_text(encoding='utf-8')
def write(p,s):return (R/p).write_text(s,encoding='utf-8')
for j in json.loads(read('.tmp/images.json')):
 im=Image.open(j['source']).convert('RGB')
 size=(1536,1024) if '/cine/' in j['dest'] else (1200,round(im.height*1200/im.width))
 im.resize(size,Image.Resampling.LANCZOS).save(R/j['dest'],'WEBP',quality=80)

s=read('asistente.js')
a=s.index('  // ------------------------------------------------------------ horario');b=s.index('  // ------------------------------------------------------------ la página',a)
s=s[:a]+"  function estado() { return { confirmado: false, abierto: null }; }\n\n"+s[b:]
a=s.index('    const e = estado();');b=s.index('    // cabecera sólida',a)
s=s[:a]+"    const est = $('#estado');\n    if (est) est.lastElementChild.textContent = 'Horario por confirmar: llama antes de ir';\n"+s[b:]
a=s.index('    // abierto/cerrado');b=s.index('\n  }',a)
s=s[:a]+"    const pil = $('#pildora');\n    if (pil) { pil.lastElementChild.textContent = 'Horario por confirmar'; pil.hidden = false; }"+s[b:]
a=s.index('  function horarioDe(');b=s.index('  function precios(',a)
s=s[:a]+"""  function horarioDe() {
    return R(`Horario por confirmar: llama antes de ir al *${TEL}* (teléfono por confirmar). No tenemos horas de apertura confirmadas.`, { op: [lnk(`Llamar al ${TEL}`, telHref)] });
  }

"""+s[b:]
s=s.replace("const R = (texto, extra = {}) => ({ texto, ...extra });","const R = (texto, extra = {}) => ({ texto: texto + (/€/.test(texto) ? '\\n\\nPrecios orientativos; el local los confirma.' : ''), ...extra });")
s=s.replace("btn('¿Qué es un kebab francés?')","btn('¿Cuánto cuesta el Menú Guada?')")
a=s.index('  function paraGrupo(');b=s.index('  function responder(',a)
s=s[:a]+"""  function paraGrupo(n) {
    const id = n === 2 ? 'menu-2' : n === 3 ? 'menu-3' : n === 4 ? 'menu-familiar' : 'menu-guada';
    const p = P(id);
    return R(`Para *${n}* podéis valorar el *${p.nombre}*: ${euros(p.precio)}.\\n${p.desc}\\nConfirmad con el local si la cantidad os encaja.`, { cards: [tarjeta(p)] });
  }

"""+s[b:]
s=s.replace(" && !/\\bkebab frances|kebabs franceses|que es un kebab\\b/.test(t)","")
a=s.index('    // qué es / recomendaciones');b=s.index("    if (/\\b(barat",s.index("    }\n",s.index("      return R(`La especialidad",a)))
s=s[:a]+"""    // Recomendaciones basadas únicamente en la carta.
    if (/\\b(recomiend\\w*|recomendacion|aconsej\\w*|sugier\\w*|que pido|que me pido|lo mejor|el mejor|especialidad|estrella|primera vez|no se que|hambre)\\b/.test(t)) {
      if (/\\bkebab\\b/.test(t) && !/\\bmenu\\b/.test(t)) return lista('Te recomiendo el kebab en pan de pita. También tienes una opción con queso:', [P('kebab-solo'), P('kebab-queso')]);
      if (/\\bmenu\\b/.test(t) && !/\\bguada\\b/.test(t)) return lista('Puedes elegir estos menús; consulta qué incluye cada uno:', [P('menu-kebab'), P('menu-durum'), P('menu-wrap')]);
      const p = P('menu-guada');
      return R(`La especialidad de la casa es el *${p.nombre}*: ${euros(p.precio)}.\\n${p.desc}`, { cards: [tarjeta(p)], op: [fichaBtn(p)] });
    }
"""+s[b:]
lines=s.splitlines()
lines=[line for line in lines if "frances|franceses|frensh" not in line]
s='\n'.join(lines)+'\n'
s=s.replace('*kebabs franceses*','*kebab y durum*').replace("sec('kebabs')","sec('kebab')").replace("['kebabs', 'menus', 'raciones']","['kebab', 'menus', 'raciones']")
s=s.replace('Menús* (con patatas y bebida):','Menús* (consulta los acompañamientos):')
s=s.replace('Lo más económico (con patatas y bebida en los menús):','Lo más económico de la carta:')
s=s.replace("p.sec !== 'raciones'","['kebab', 'durum', 'menus', 'wraps', 'hamburguesas', 'pizzas', 'platos'].includes(p.sec)")
s=s.replace('no llega para un menú (el más económico es el','no llega para un plato principal (el más económico es el')
s=s.replace('Extras: doble carne +2 €, extra de carne +1,50 €.','Extras de muestra, por confirmar: ${EXTRAS.map(x => `${x.nombre} +${euros(x.precio)}`).join(\', \')}.')
s=s.replace("Array.isArray(p.alergenos) ? 'ninguno de los 14 principales en la receta' : 'sin datos todavía, pregúntalo en el local'","'sin datos todavía, pregúntalo en el local'")
s=s.replace('Todo se hace en la misma cocina y freidora, así que puede haber trazas:','No tenemos confirmadas las recetas ni las posibles trazas:')
s=s.replace('incluye patatas y bebida.','indica bebida en su descripción.')
s=s.replace('Calle Zaragoza, 15 · Guadalajara','${F.direccion} (dirección por confirmar)')
s=s.replace('*${F.direccion}*.','*${F.direccion}* (dirección por confirmar con el local).')
s=s.replace('Teléfono del local: *${TEL}*','Teléfono del local: *${TEL}* (por confirmar)')
s=s.replace('o pásate por la calle Zaragoza, 15.','o consulta la dirección propuesta: ${F.direccion} (por confirmar).')
s=s.replace('Una salsa más cuesta','El extra de muestra, pendiente de confirmar, cuesta')
s=s.replace('Y cualquier plato lo puedes pedir con salsa picante: dilo al pedir.','Consulta el picante y las salsas disponibles en el local.')
s=s.replace("return R('Los *menús llevan bebida* incluida. Qué bebidas hay ese día te lo dicen en el local; en la carta no vienen detalladas.');","return lista('Bebidas de la carta:', sec('bebidas'));")
s=s.replace('Extras:\\n','Extras de muestra, por confirmar:\\n')
# Las respuestas de opciones sin carne salen de las etiquetas de la ficha.
a=s.index("      if (!hay('menu-falafel'");b=s.index('\n    }',a)
s=s[:a]+"      return lista('Sin carne, en la carta:', PLATOS.filter(p => (p.etiquetas || []).includes('sincarne')), `Consulta ingredientes, salsas y preparación en el local al ${TEL}. No tenemos confirmadas opciones veganas.`);"+s[b:]
write('asistente.js',s)

s=read('carta.js')
s=re.sub(r'const SECC = .*?;',"const SECC = Object.fromEntries(F.secciones.map(s => [s.id, s.titulo]));",s,count=1)
s=s.replace("'kebabs'","'kebab'")
s=s.replace('Calle Zaragoza, 15 · Guadalajara','${esc(F.direccion)} · por confirmar')
a=s.index('  function hoyTxt()');b=s.index('  function abre(',a)
s=s[:a]+"  function hoyTxt() { return 'Horario por confirmar: llama antes de ir'; }\n"+s[b:]
a=s.index('    const est = window.__estadoGuada');b=s.index("    document.documentElement.classList.add('con-ficha');",a)
s=s[:a]+"""    $('#ubiEstado').textContent = 'Horario por confirmar';
    $('#ubiHoy').textContent = 'Horario por confirmar: llama antes de ir';
    const sem = $('#ubiSemana');
    if (sem) sem.innerHTML = F.horario.map(x => `<li><span>${esc(x.dia)}</span><b>Por confirmar</b></li>`).join('');
"""+s[b:]
s=s.replace('<h3>Extras</h3>','<h3>Extras de muestra · por confirmar</h3>')
s=s.replace('<p class="f-desc">','<p class="f-aviso">Precios orientativos; el local los confirma. Foto ilustrativa.</p><p class="f-desc">')
s=s.replace('No lleva ninguno de los 14 alérgenos principales en su receta.','Alérgenos sin confirmar; pregunta en el local.')
write('carta.js',s)

s=read('cine.js')
s=re.sub(r'const TEMAS = \{.*?\};',"const TEMAS = { 'kebab-solo':'#4f5d2f', 'durum-solo':'#c4581b' };",s,flags=re.S)
s=s.replace("['#7a1f3d', '#2f5d3a', '#5a2d82', '#7c4a12']","['#4f5d2f', '#934016', '#68713f', '#a85b25']")
s=s.replace('const recorte = (id) => `img/recortes/${id}.webp`;','const recorte = (id) => { const p = window.FICHA?.secciones.flatMap(s => s.platos).find(p => p.id === id); return p?.foto ? `img/${p.foto}.webp` : "img/icono.svg"; };')
s=s.replace("img.classList.toggle('sin-recorte', !src.endsWith(recorte(id)));","img.classList.add('sin-recorte');")
s=s.replace("if (q === 'kebabs') return $$('.lista-kebabs .fila[data-abre]').length || +el.textContent;","if (q === 'kebab' || q === 'ofertas') return window.FICHA?.secciones.find(s => s.id === q)?.platos.length || +el.textContent;")
# El desplazamiento gobierna el encadenado de planos; se conserva el fundido y el zoom originales.
s=s.replace('const objetivo = () => act;',"const objetivo = () => { const distancia = Math.max(1, sec.offsetHeight - innerHeight); const progreso = clamp(-sec.getBoundingClientRect().top / distancia); act = Math.min(n - 1, Math.floor(progreso * n)); avance = clamp(progreso * n - act); return clamp(progreso * (n - 1), 0, n - 1); };")
s=re.sub(r"      if \(visible && !document.hidden && ahora - t0r > ENTRADA \* 0.6\) \{.*?\n      \}", '',s,flags=re.S)
s=s.replace("etapas.forEach((l, i) => l.addEventListener('click', () => { ir(i); pedir(); }));","etapas.forEach((l, i) => l.addEventListener('click', () => { scrollTo({ top: sec.getBoundingClientRect().top + scrollY + (sec.offsetHeight - innerHeight) * i / (n - 1), behavior:'smooth' }); pedir(); }));")
write('cine.js',s)
write('cine.css',read('cine.css')+'\n/* Capítulos encadenados al bajar. */\nhtml.cine-on .portada.cine { height:400svh; }\nhtml.cine-on .cine-escena { position:sticky; top:0; height:100svh; }\n@media (prefers-reduced-motion: reduce) { html.cine-on .portada.cine { height:auto; } .cine-escena { position:relative; } }\n')

# La imagen de familia es ilustrativa: no promete representar cada oferta exacta.
s=read('index.html').replace('Calle Zaragoza, 15 · Guadalajara','Calle Zaragoza, 15 · 19005 Guadalajara (por confirmar)')
s=s.replace('<span class="antetitulo">La especialidad de la casa</span>','<span class="antetitulo">Elige el tuyo</span>')
s=s.replace('Mapa: Kebab Guada en la calle Guada de Guadalajara','Mapa: Kebab Guada, Calle Zaragoza, 15, Guadalajara')
write('index.html',s)
print('Imágenes y comportamiento adaptados')
