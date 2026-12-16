from pathlib import Path
import json, re, unicodedata

R = Path(__file__).resolve().parents[1]
def read(p): return (R/p).read_text(encoding='utf-8')
def write(p,s): (R/p).write_text(s,encoding='utf-8')
F=json.loads(read('ficha.json'))
F.update(nombre='Kebab Guada',lema='Kebab, durum y pizza turca en Guadalajara',direccion='Calle Zaragoza, 15 · 19005 Guadalajara',telefono='949 41 06 62',horarioConfirmado=False,
 mapa='https://www.google.com/maps/search/?api=1&query=Kebab%20Guada%2C%20Calle%20Zaragoza%2015%2C%20Guadalajara',
 mapaEmbed='https://maps.google.com/maps?q=Kebab%20Guada%2C%20Calle%20Zaragoza%2015%2C%20Guadalajara&z=17&hl=es&output=embed',
 salsa='Consulta las salsas y los extras disponibles en el local.',
 avisoPrecios='Precios orientativos de su carta en Glovo; el local confirma los precios y la disponibilidad.',
 avisoAlergenos='Alérgenos orientativos, pregunta en el local. Las recetas y posibles trazas no están confirmadas. Si tienes alergias o intolerancias, consulta antes de comer.',
 porConfirmar=['Dirección: Calle Zaragoza, 15 · 19005 Guadalajara.', 'Teléfono: 949 41 06 62.', 'Horario de muestra heredado: no es el horario confirmado del negocio.', 'Precios orientativos facilitados de la carta en Glovo: confirmar precios, composición y disponibilidad.', 'Extras de muestra: confirmar nombres, disponibilidad y suplementos.', 'Alérgenos e ingredientes: repasar cada plato y posibles trazas con el dueño.', 'Fotos reales del local y platos: las imágenes de esta propuesta son ilustrativas.'])
F['secciones']=[]
def sec(id,titulo,nota='Precios orientativos; confirma en el local.'):
 s=dict(id=id,titulo=titulo,nota=nota,platos=[]); F['secciones'].append(s); return s['platos']
def p(l,id,n,pr,desc='',foto=None,ingredientes=None,et=None,claves=None,**kw):
 d=dict(id=id,nombre=n,precio=pr,claves=claves or [unicodedata.normalize('NFD',n.lower()).encode('ascii','ignore').decode()],desc=desc or n+'. Consulta la composición en el local.',lleva=desc,ingredientes=ingredientes or [],etiquetas=et or [],conExtras=False)
 if foto:d['foto']='fotos/'+foto
 d.update(kw);l.append(d);return d
k=sec('kebab','Kebab')
base=['Pan de pita','Carne de ternera o pollo','Ensalada','Salsa']
p(k,'kebab-solo','Kebab solo',5,'Pan de pita con carne de ternera o pollo, ensalada y salsa.','menu-kebab',base,claves=['kebab','kebab solo'],carnes=['Ternera','Pollo'],conExtras=True)
p(k,'kebab-queso','Kebab con queso de oveja',5.5,'Kebab en pan de pita con queso de oveja.','menu-kebab',base+['Queso de oveja'],claves=['kebab con queso','kebab queso','kebab con queso de oveja'])
p(k,'kebab-doble','Kebab doble',6.5,'Kebab doble en pan de pita, con ensalada y salsa.','menu-kebab',base,claves=['kebab doble'])
p(k,'kebab-vegetal','Kebab vegetal',4.5,'Kebab vegetal sin carne. Confirma los ingredientes y la salsa en el local.',None,et=['sincarne'],claves=['kebab vegetal','vegetal'])
p(k,'kebab-falafel','Kebab de falafel',4.5,'Kebab con falafel, sin carne.','falafel',['Falafel'],['sincarne'],['kebab de falafel','kebab falafel'])
d=sec('durum','Durum')
p(d,'durum-solo','Durum solo',6,'Durum con carne de ternera o pollo, ensalada y salsa.','menu-durum',['Carne de ternera o pollo','Ensalada','Salsa'],claves=['durum','durum solo','rollo'],conExtras=True)
p(d,'durum-doble','Durum doble',7,'Durum doble con carne, ensalada y salsa.','menu-durum',claves=['durum doble'])
m=sec('menus','Menús','Consulta qué incluye cada menú. Precios orientativos.')
for id,n,pr,desc,foto,ings in [
 ('kebab','Kebab',7.5,'Kebab, patatas y refresco de 330 ml.','menu-kebab',['Kebab','Patatas','Refresco 330 ml']),
 ('hamburguesa','Hamburguesa',7.99,'Menú Hamburguesa. Confirma los acompañamientos en el local.','menu-hamburguesa',['Hamburguesa']),
 ('wrap','Wrap',8,'Wrap crujiente, patatas y refresco.','wrap-crujiente',['Wrap crujiente','Patatas','Refresco']),
 ('alitas','Alitas de pollo',8.5,'6 alitas, patatas y refresco.','menu-alitas',['6 alitas de pollo','Patatas','Refresco']),
 ('durum','Durum',8.5,'Menú Durum. Confirma los acompañamientos en el local.','menu-durum',['Durum']),
 ('plato','Plato',9,'Plato kebab y refresco.','menu-plato',['Plato kebab','Refresco']),
 ('lahmacun','Lahmacun',9,'Lahmacun, patatas y refresco.','lahmacun',['Lahmacun','Patatas','Refresco']),
 ('arroz-carne','Arroz con carne',7.5,'Menú Arroz con carne. Confirma los acompañamientos en el local.','plato-arroz',['Arroz','Carne']),
 ('infantil','Infantil',5.5,'Carne, patatas y bebida.',None,['Carne','Patatas','Bebida'])]:
 p(m,'menu-'+id,'Menú '+n,pr,desc,foto,ings,claves=['menu '+n.lower()]+(['menu alitas'] if id=='alitas' else []))
o=sec('ofertas','Ofertas familiares')
for id,n,pr,desc,ings in [
 ('2','Menú para 2 personas',13,'Durum, kebab, patatas, salsas y 2 refrescos de 330 ml.',['Durum','Kebab','Patatas','Salsas','2 refrescos 330 ml']),
 ('3','Menú para 3 personas',18.99,'3 kebabs, patatas, salsa y refresco de 1 L.',['3 kebabs','Patatas','Salsa','Refresco 1 L']),
 ('familiar','Menú Familiar',20.99,'4 kebabs, patatas, salsas y refresco de 1 L.',['4 kebabs','Patatas','Salsas','Refresco 1 L']),
 ('guada','Menú Guada',24.99,'3 kebabs, 2 durums, patatas, salsas y refresco de 2 L.',['3 kebabs','2 durums','Patatas','Salsas','Refresco 2 L'])]:
 p(o,'menu-'+id,n,pr,desc,'menu-familiar',ings,['estrella'] if id=='guada' else ['compartir'],[n.lower(),'menu '+id],gancho='La especialidad de la casa' if id=='guada' else 'Para compartir')
w=sec('wraps','Wraps');p(w,'wrap-crujiente','Wrap crujiente',6.5,'Pollo, lechuga, tomate, queso y mayonesa.','wrap-crujiente',['Pollo','Lechuga','Tomate','Queso','Mayonesa'],claves=['wrap crujiente','wrap'])
h=sec('hamburguesas','Hamburguesas');p(h,'hamburguesa-doble','Hamburguesa doble',6,'Carne o pollo, queso, lechuga, tomate, cebolla y salsa.','menu-hamburguesa',['Carne o pollo','Queso','Lechuga','Tomate','Cebolla','Salsa'],claves=['hamburguesa doble','hamburguesa'])
z=sec('pizzas','Pizzas turcas')
p(z,'pizza-turca','Pizza turca',6.5,'Pizza turca. Consulta los ingredientes en el local.','lahmacun',claves=['pizza turca','lahmacun','pizza'])
p(z,'pizza-turca-doble','Pizza turca doble',7.5,'Pizza turca doble. Consulta los ingredientes en el local.','lahmacun',claves=['pizza turca doble','lahmacun doble'])
l=sec('platos','Platos kebab')
for id,n,pr,desc,foto in [
 ('plato-kebab','Plato kebab',7.5,'Plato de kebab; confirma los acompañamientos en el local.','menu-plato'),
 ('plato-kebab-doble','Plato kebab doble',8.5,'Pan, patatas, ternera o pollo, ensalada y salsa.','menu-plato'),
 ('plato-arroz','Plato kebab con arroz',8.5,'Plato de kebab con arroz.','plato-arroz'),
 ('plato-doble-arroz','Plato kebab doble con arroz',9,'Plato de kebab doble con arroz.','plato-arroz'),
 ('plato-especial','Plato kebab especial',9.5,'Plato kebab especial. Consulta su composición en el local.','menu-plato'),
 ('plato-falafel','Plato de falafel',6.5,'Pan tostado, patatas, queso de oveja, falafel, ensalada y salsa.','menu-falafel'),
 ('arroz-carne','Arroz blanco con carne',6,'Arroz blanco con carne.','plato-arroz')]:
 p(l,id,n,pr,desc,foto,et=['sincarne'] if id=='plato-falafel' else [],claves=[n.lower()]+(['falafel','plato falafel'] if id=='plato-falafel' else []))
e=sec('ensaladas','Ensaladas')
p(e,'ensalada-turca','Ensalada turca',5,'Lechuga, tomate, cebolla, pepino, pimiento, queso y aceitunas.','ensalada-turca',['Lechuga','Tomate','Cebolla','Pepino','Pimiento','Queso','Aceitunas'],['sincarne'])
p(e,'ensalada-atun','Ensalada de atún',5.5,'Ensalada de atún. Consulta los demás ingredientes en el local.',None,['Atún'],claves=['ensalada de atun','ensalada atun'])
p(e,'ensalada-granja','Ensalada granja',6.5,'Lechuga, tomate, pepino, pollo y huevo cocido.','ensalada-granja',['Lechuga','Tomate','Pepino','Pollo','Huevo cocido'])
r=sec('raciones','Raciones')
for id,n,pr,foto in [
 ('patatas-fritas','Patatas fritas',3.5,'patatas-fritas'),('barritas-pescado','Barritas de pescado',4,None),('nuggets','Nuggets de pollo (6)',4.3,'nuggets'),('aros-cebolla','Aros de cebolla',5,'aros-cebolla'),('patatas-bravas','Patatas bravas',5,'patatas-bravas'),('nachos-queso','Nachos con queso',5.9,'nachos-queso'),('patatas-deluxe','Patatas deluxe',6,'patatas-deluxe'),('deluxe-queso','Patatas deluxe con queso',6,'patatas-deluxe'),('jalapenos','Jalapeños con queso (6)',6.5,'jalapenos'),('fingers-mozzarella','Fingers de mozzarella (6)',6.5,'fingers-mozzarella')]:
 p(r,id,n,pr,n+'.',foto,claves=[n.lower(),n.split(' (')[0].lower(),id.replace('-',' ')],et=['picante'] if id in ['jalapenos','patatas-bravas'] else [])
for id,n,prices,foto in [('gambas-gabardina','Gambas gabardina',[5,6.5],'gambas-gabardina'),('muslitos-cangrejo','Muslitos de cangrejo',[5,5.99],None),('calamares','Calamares a la romana',[5.5,6.5],'calamares')]:
 for q,pr in zip([7,9],prices):p(r,f'{id}-{q}',f'{n} ({q})',pr,f'{q} unidades.',foto,claves=[f'{n.lower()} {q}',f'{id.replace("-"," ")} {q}',f'{q} {id.replace("-"," ")}',n.lower(),id.replace('-',' ')])
t=sec('postres','Postres');p(t,'baklava','Baklava (1 ud.)',1.5,'Una unidad de baklava.','baklava',claves=['baklava','postre'])
b=sec('bebidas','Bebidas');p(b,'refresco-lata','Refresco lata 330 ml',1.8,'Cola, naranja o limón. Lata de 330 ml.',None,claves=['refresco lata','refresco 330 ml','lata','cola','naranja','limon']);p(b,'refresco-litro','Refresco 1 L',3,'Refresco de 1 litro.',None,claves=['refresco 1 l','refresco 1 litro','refresco litro'])
write('ficha.json',json.dumps(F,ensure_ascii=False,indent=2)+'\n')

# Mantener los componentes y sus clases, renombrando el antiguo escaparate.
for name in ['index.html','estilos.css','cine.css','cine.js','carta.js','asistente.js','construir.py']:
 s=read(name).replace('San Roque','Guada').replace('SanRoque','Guada').replace('sanroque','guada').replace('SR_','KG_')
 s=s.replace('949 406 665','949 41 06 62').replace('949406665','949410662')
 s=s.replace('Calle Guada, 1','Calle Zaragoza, 15').replace('calle Guada, 1','calle Zaragoza, 15')
 s=s.replace('tacos','kebabs').replace('Tacos','Kebabs').replace('TACOS','KEBABS').replace('taco','kebab').replace('Taco','Kebab')
 for a,b in {'#d3202e':'#c4581b','#a8141f':'#934016','#8f1d22':'#4f5d2f','#c81e2b':'#c4581b','#f3a9b0':'#c8d1a7','211, 32, 46':'196, 88, 27','211,32,46':'196,88,27'}.items():s=s.replace(a,b)
 write(name,s)

s=read('index.html')
s=re.sub(r'<!-- (kebabs|carta|horario):inicio -->.*?<!-- \1:fin -->',lambda m:f'<!-- {m[1]}:inicio --><!-- {m[1]}:fin -->',s,flags=re.S)
s=re.sub(r'<title>.*?</title>','<title>Kebab Guada · Kebab, durum y pizza turca en Guadalajara</title>',s)
s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',r'\1Propuesta de web de Kebab Guada. Kebab, durum y pizza turca en Guadalajara. Carta con precios orientativos y datos por confirmar.',s)
s=re.sub(r'(<meta property="og:title" content=")[^"]*',r'\1Kebab Guada · Kebab, durum y pizza turca en Guadalajara',s)
s=s.replace('family=Anton&','family=Bricolage+Grotesque:wght@600;700;800&')
s=s.replace('img/compartir.jpg','img/cine/kebab.webp')
ld={'@context':'https://schema.org','@type':'WebPage','name':'Kebab Guada · Propuesta de web','description':'Prototipo no oficial. Dirección y teléfono por confirmar con el local.','about':{'@type':'Restaurant','name':F['nombre'],'servesCuisine':['Kebab','Durum','Pizza turca'],'telephone':'+34949410662','address':{'@type':'PostalAddress','streetAddress':'Calle Zaragoza, 15','postalCode':'19005','addressLocality':'Guadalajara','addressCountry':'ES'},'hasMap':F['mapa'],'hasMenu':'#carta'}}
s=re.sub(r'(<script type="application/ld\+json">).*?(</script>)',lambda m:m[1]+'\n'+json.dumps(ld,ensure_ascii=False)+'\n'+m[2],s,flags=re.S)
s=re.sub(r'<p class="aviso">.*?</p>','<p class="aviso">Propuesta de web de ImpactWere para Kebab Guada. No es la web oficial del local</p>',s)
s=s.replace('<span class="firma">Guada</span>','<span class="firma">Kebab Guada</span>').replace('Kebabs · Kebab','Kebab · Durum')
nav=''.join(f'<a href="{href}">{name}</a>' for href,name in [('#kebab','Kebab'),('#b-durum','Durum'),('#b-menus','Menús'),('#ofertas','Ofertas'),('#b-raciones','Raciones'),('#visita','Horario')])
s=re.sub(r'(<nav class="menu"[^>]*>).*?(</nav>)',lambda m:m[1]+nav+'<span class="menu-ind" aria-hidden="true"></span>'+m[2],s,flags=re.S)
s=re.sub(r'(<nav class="secc-movil"[^>]*>).*?(</nav>)',lambda m:m[1]+nav+m[2],s,flags=re.S)
s=re.sub(r' data-video="[^"]*"','',s)
s=s.replace('img/cine/relleno.webp','img/cine/pan.webp').replace('img/cine/plancha.webp','img/cine/relleno.webp')
s=s.replace('width="1254" height="1254"','width="1536" height="1024"')
s=s.replace('40,630 N <b>·</b> 3,162 O','Carta orientativa')
caps=[('El asador','Kebab y durum','pizza turca','en Guadalajara','Kebab, durum y pizza turca en Guadalajara. Menús desde <span data-desde="menus">5,50 €</span>. Precios orientativos; el local los confirma.'),('El pan','Todo empieza','con el pan','','Pan de pita para tu kebab. También puedes elegir un durum.'),('El relleno','Carne, ensalada','y salsa','','Ternera o pollo, ensalada y salsa: el relleno de tu kebab.'),('Tu kebab','A tu gusto','para compartir','','La especialidad de la casa: Menú Guada. 3 kebabs, 2 durums, patatas, salsas y refresco de 2 L.')]
parts=[]
for i,(label,a,b,c,desc) in enumerate(caps):
 tag='h1' if i==0 else 'p';ident=' id="t-portada"' if i==0 else ''
 parts.append(f'<div class="cine-cap" data-cap="{i}"><span class="cine-marca"><b>// 0{i+1}</b> {label}</span><{tag}{ident} class="cine-t"><span class="ln"><span>{a}</span></span><span class="ln l2"><span>{b}</span></span>'+ (f'<span class="ln l3"><span>{c}</span></span>' if c else '')+f'</{tag}><p class="cine-p entrada">{desc}</p>'+('<div class="sello"><div><small>Menú Guada</small><b data-pr="menu-guada" data-fmt="e">24,99€</b><small>orientativo</small></div></div>' if i==3 else '')+'</div>')
s=re.sub(r'<div class="wrap cine-textos">.*?<div class="wrap cine-pie">','<div class="wrap cine-textos">'+''.join(parts)+'</div>\n<div class="wrap cine-pie">',s,flags=re.S)
s=re.sub(r'<ol class="cine-barra".*?</ol>','<ol class="cine-barra" aria-hidden="true">'+''.join(f'<li><i></i>{c[0]}</li>' for c in caps)+'</ol>',s,flags=re.S)
s=re.sub(r'https://www.google.com/maps/(?:search|dir)/\?[^"\s]+',F['mapa'].replace('&','&amp;'),s)
s=re.sub(r'https://maps.google.com/maps\?[^"\s]+',F['mapaEmbed'].replace('&','&amp;'),s)
s=re.sub(r'<span>Abierto todos los días desde las.*?</span>','<span>Horario por confirmar: llama antes de ir</span>',s)
s=re.sub(r'<ul><li>Kebab de kebab</li>.*?</ul>','<ul><li>Kebab</li><li>Durum</li><li>Menú Guada</li><li>Falafel</li><li>Wrap crujiente</li><li>Pizza turca</li><li>Baklava</li></ul>',s)
s=s.replace('Comer bien por <span class="firma">menos de 9 €</span>','Para ti o <span class="firma">para compartir</span>')
offers=[]
for cls,id,title,label in [('a','menu-2','Para dos','Para compartir'),('b','menu-guada','Menú Guada','La especialidad de la casa'),('c','menu-kebab','Menú Kebab','Menú')]:
 dish=next(p for section in F['secciones'] for p in section['platos'] if p['id']==id)
 offers.append(f'<a class="oferta oferta-{cls}" href="#p-{id}" data-plato="{id}"><div class="oferta-img"><img src="img/{dish["foto"]}.webp" alt="{dish["nombre"]}, imagen orientativa" width="1200" height="1200" loading="lazy"></div><div class="oferta-txt"><span class="etq">{label}</span><h3>{title}</h3><p>{dish["desc"]}</p></div><span class="precio"><b data-pr="{id}" data-fmt="n">{dish["precio"]}</b><small>€</small></span></a>')
s=re.sub(r'<div class="ofertas-grid">.*?<ul class="ventajas">','<div class="ofertas-grid">'+''.join(offers)+'</div><ul class="ventajas">',s,flags=re.S)
s=re.sub(r'<ul class="ventajas">.*?</ul>','<ul class="ventajas"><li><b>Horario por confirmar</b><span>Llama antes de ir</span></li><li><b>Precios orientativos</b><span>El local los confirma</span></li><li><b>También sin carne</b><span>Kebab vegetal y falafel</span></li><li><b>Guadalajara</b><span>Calle Zaragoza, 15 · dirección por confirmar</span></li></ul>',s,flags=re.S)
s=s.replace('data-cuenta="kebabs"','data-cuenta="kebab"').replace('kebabs franceses','kebabs en pita').replace('data-cuenta="dias">7','data-cuenta="ofertas">4').replace('días a la semana','ofertas familiares')
s=s.replace('img/recortes/kebab-kebab.webp','img/cine/kebab.webp')
s=re.sub(r'alt="Kebab francés[^\"]*"','alt="Kebab de pita con carne, ensalada y salsa, imagen orientativa"',s)
s=s.replace('width="820" height="490"','width="1536" height="1024"').replace('/06','/07').replace('Kebab de kebab<b data-pr="kebab-kebab"','Kebab solo<b data-pr="kebab-solo"')
s=s.replace('El kebab <span class="firma">francés</span>','Kebab <span class="firma">y durum</span>')
s=s.replace('No es el kebab mexicano: es una tortilla de trigo grande, rellena y cerrada, que se tuesta en la plancha hasta que cruje.','Pan de pita o durum: elige cómo disfrutar tu kebab. También tienes kebab vegetal y de falafel.')
s=re.sub(r'<ol class="pasos">.*?</ol>','<ol class="pasos"><li><span class="ico" aria-hidden="true">🥙</span><div><b>Elige el formato</b><span>Kebab en pan de pita o durum.</span></div></li><li><span class="ico" aria-hidden="true">🥩</span><div><b>El relleno</b><span>Carne de ternera o pollo, ensalada y salsa.</span></div></li><li><span class="ico" aria-hidden="true">🌱</span><div><b>Opciones sin carne</b><span>Kebab vegetal o de falafel; consulta sus ingredientes.</span></div></li></ol>',s,flags=re.S)
s=s.replace('<h3>Kebabs</h3>','<h3>Kebab y durum</h3>')
s=s.replace('Precios de la carta del local','Precios orientativos · carta en Glovo').replace('Menús con patatas y bebida, pizzas y raciones. Si dudas, pregunta al asistente: te dice qué lleva cada cosa y cuánto sale.','Precios orientativos: el local confirma los precios y la disponibilidad. Consulta qué incluye cada menú. Las fotos son ilustrativas.')
s=re.sub(r'(<nav class="saltos"[^>]*>).*?(</nav>)',lambda m:m[1]+'<ul>'+''.join(f'<li><a href="#{"kebab" if x["id"]=="kebab" else "b-"+x["id"]}">{x["titulo"]}</a></li>' for x in F['secciones'])+'</ul>'+m[2],s,flags=re.S)
s=re.sub(r'<section class="opiniones".*?</section>','',s,flags=re.S)
s=s.replace('<h2 class="titulo" id="t-visita">Calle Zaragoza, 15</h2>','<h2 class="titulo" id="t-visita">Calle Zaragoza, 15</h2><p class="bajada">19005 Guadalajara · Dirección y teléfono por confirmar con el local.</p>')
s=s.replace('<small>Llámanos</small>','<small>Teléfono por confirmar</small>').replace('En festivos puede cambiar: si vas justo de hora, llama antes.','Horario por confirmar: llama antes de ir.')
s=s.replace('en la calle Guada de Guadalajara','en Calle Zaragoza, 15, Guadalajara').replace('Kebabs franceses · Kebab','Kebab · Durum · Pizza turca').replace('Kebabs franceses','Kebab y durum').replace('en el centro de Guadalajara','en Guadalajara').replace('Guada</p>','Kebab Guada</p>')
s=s.replace('Precios según la carta expuesta en el local.','Precios orientativos de la carta en Glovo; el local los confirma.').replace('img/fotos/portada.webp','img/cine/kebab.webp').replace('width="1800" height="1200"','width="1536" height="1024"').replace('En el centro, a pie de calle','19005 Guadalajara · dirección por confirmar').replace('Abierto todos los días','Horario por confirmar: llama antes de ir')
s=re.sub(r'<div class="ubi-resenas">.*?</div>\s*</div>\s*</div>','',s,flags=re.S)
s=s.replace('Asistente de Guada','Asistente de Kebab Guada').replace('Respuestas orientativas con la carta del local.','Precios orientativos; el local los confirma.').replace('Horario de toda la semana','Horario pendiente de confirmar')
write('index.html',s)

# Generador local: conservar la generación estática y eliminar acceso remoto.
s=read('construir.py')
start=s.index('CARTA_PANEL =');end=s.index('F = json.loads',s.index('import sys'))
s=s[:start]+s[end:]
s=s[:s.index('# imagen para compartir')]
s=s.replace('if s["id"] == "kebabs":','if s["id"] == "kebab":')
s=s.replace('s = next(x for x in F["secciones"] if x["id"] == "kebabs")','s = {"platos": [p for sec in F["secciones"] if sec["id"] in ("kebab", "durum") for p in sec["platos"]]}')
s=s.replace('id="p-{e(p["id"])}" data-abre','id="lista-{e(p["id"])}" data-abre')
# IDs de la sección destacada: los de kebab son los enlaces canónicos; durum está en la carta.
s=s.replace('id="lista-{e(p["id"])}"', 'id="{("p-" if p["id"].startswith("kebab-") else "lista-") + e(p["id"])}"')
s=s.replace('Para cualquier kebab, durum o menú.','Extras de muestra: disponibilidad y suplementos por confirmar.')
s=s.replace('{e(d["abre"])} – {e(d["cierra"])}','Por confirmar').replace('Horario de apertura','Horario por confirmar: llama antes de ir')
s=s.replace('if v["nombre"] == "con queso"','')
s=s.replace('"kebabs": "#e4572e"','"kebab": "#c4581b", "durum": "#4f5d2f"')
write('construir.py',s)
write('conexion.js',"// Prototipo local: sin conexión a servicios remotos.\nwindow.KG_CONEXION = { url: '', clave: '' };\n")
write('viva.js',"""/* Kebab Guada: carga exclusivamente la carta estática generada desde ficha.json. */
(() => {
  'use strict';
  window.KG_FOTO = (f) => !f ? 'img/icono.svg' : `img/${f}.webp`;
  for (const src of ['carta.js', 'asistente.js']) {
    const script = document.createElement('script');
    script.src = src; script.async = false; document.body.append(script);
  }
})();
""")
s=read('estilos.css').replace('"Anton", "Impact", "Arial Narrow"','"Bricolage Grotesque", "Arial"')
s=s.replace('colores del propio cartel del local: crema, rojo del marco, rosa de la firma y negro de brasa','propuesta visual: naranja tostado, verde oliva y crema')
s+='\n/* Identidad del prototipo Guada. */\n:root { --oliva:#4f5d2f; }\n.etq-sincarne,.antetitulo { color:var(--oliva); }\n.marca .firma { font-family:var(--f-titulo); font-size:clamp(20px,2.1vw,29px); font-weight:800; letter-spacing:-1px; }\n.firma-sec .grande { font-family:var(--f-titulo); font-weight:800; font-size:clamp(64px,14vw,200px); }\n.plato { cursor:pointer; }\n'
write('estilos.css',s)
for name in ['img/logo.svg','img/icono.svg']:
 s=read(name).replace('#d3202e','#c4581b').replace('#ffb347','#4f5d2f')
 s=s.replace('<svg ', '<svg role="img" aria-label="Kebab Guada" ',1)
 write(name,s)
