# Kebab Guada

Prototipo informativo de ImpactWere para enseñar al local. No es su web oficial: no recibe pedidos. Tiene un **panel de gestión de la carta** en `panel/` (https://impactwere.com/kebab-guada/panel/), en modo demostración: ver `PANEL.md`.

Para cambiar la carta, edita **ficha.json** y ejecuta `python construir.py` (Python 3.12+ y Pillow). Se actualizan `index.html` y `ficha.js`; no edites sus datos generados a mano. Para verla: `python pruebas/servidor.py . 8795` y abre `http://127.0.0.1:8795`.

Diseño propio para no parecerse a Kebab San Roque, del que sale el código (San Roque es oscura, con brasa, humo, llamas y letras condensadas en mayúsculas). Guada es «patio de tarde» y está en `patio.css`, que se carga la última: crema (`#f6eee1`), terracota (`#a8431d`), oliva (`#5a6b2b` / `#36411a`), azafrán (`#e9a23b`) y café (`#2a1d14`); sin azul. Cabecera clara con cenefa de kilim, fotos en arco, botones rectangulares redondeados, cinta oliva, ofertas en terracota, visita en oliva y una firma en degradado de terracota sin fuego. Sin humo, chispas ni llamas (se quitaron sus lienzos). Letras: Fraunces (títulos, en minúsculas y cursiva para la firma) y DM Sans (texto), servidas desde `fuentes/`. Los colores de cada sección de la carta están en `TONO_SEC` de `construir.py`.

La portada pasa sus cuatro capítulos sola, por tiempo, y deja bajar en cualquier momento. Pan, relleno y kebab llevan un vídeo de fondo en `img/cine/video/` (y su recorte `-movil.mp4`); el asador es una foto fija propia (el vídeo y la foto de San Roque se quitaron). Pan, relleno y kebab son clips de Dreamina (Seedance 1.0 Fast) hechos a partir de su foto; los originales están en `../Vídeos/clips-ia/` y se convierten en bucle sin corte con `python preparar_videos.py`. Llevan la marca «AI» de Dreamina en una esquina.

## Por confirmar con el dueño

- Dirección y teléfono.
- Horario: los valores conservados en la ficha son de muestra; la web no anuncia apertura.
- Precios orientativos de la carta en Glovo, ingredientes y disponibilidad.
- Extras de muestra y suplementos.
- Alérgenos y posibles trazas.
- Fotos reales del local y de los platos: las actuales son ilustraciones hechas con IA (GPT) y los vídeos de la portada, generados con IA (Dreamina); la web lo dice en la privacidad.

## Comprobaciones

`node pruebas/revisar.mjs .` revisa HTML y enlaces. `node pruebas/asistente.mjs` prueba respuestas y precios sin instalar nada. `node pruebas/recorridos.mjs` comprueba escritorio, móvil, diálogos y animación con el navegador indicado en `CHROME` y puppeteer-core disponible.

`node pruebas/panel-demo.mjs <url>` prueba el panel de demostración de punta a punta (precio, alta, foto, aviso, ocultar un agotado y recuperar el original desde ambas pestañas) a 390 px. Con `ANCHO=320` repite las mismas acciones en el móvil más estrecho. Fotos de la carta: `img/carta/<id-del-plato>.webp`, una por producto, recortadas de las rejillas 3×3 que hizo GPT con luz de tarde, fondo crema y papel naranja (originales en `../Imágenes/gpt-rescate/`, fuera de git). Sin foto todavía: ensalada de atún, patatas fritas y barritas de pescado; las ensaladas turca y granja conservan su foto de `img/fotos/`. La foto del asador (`img/cine/asador.webp`), la del Menú Guada en ofertas (`img/fotos/mesa-menu.webp`) y la de compartir (`img/compartir.jpg`) salen de la misma tanda. Ningún archivo de la web es ya una copia de San Roque, salvo el dibujo de iconos `img/iconos.svg`. Se convirtieron a WebP de calidad 80 con Pillow porque el FFmpeg instalado devolvió «acceso denegado».
