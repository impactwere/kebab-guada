# Kebab Guada

Prototipo informativo de ImpactWere para enseñar al local. No es su web oficial: no recibe pedidos. Tiene un **panel de gestión de la carta** en `panel/` (https://impactwere.com/kebab-guada/panel/), en modo demostración: ver `PANEL.md`.

Para cambiar la carta, edita **ficha.json** y ejecuta `python construir.py` (Python 3.12+ y Pillow). Se actualizan `index.html` y `ficha.js`; no edites sus datos generados a mano. Para verla: `python pruebas/servidor.py . 8795` y abre `http://127.0.0.1:8795`.

Diseño propio para no parecerse a Kebab San Roque, del que sale el código (San Roque es toda oscura, brasa y rojo; Guada tiene la carta clara sobre un dibujo de azulejo azul y las ofertas en azul azulejo, en `azulejo.css`): azul de azulejo (`#2348a8`) sobre noche (`#0c1424`), azafrán (`#f5b301`) de acento y verde azulado (`#0f766e`) para el durum. Letras: Big Shoulders Display (títulos), Figtree (texto) y Caveat Brush (firma). Los colores de cada sección de la carta están en `TONO_SEC` de `construir.py`.

La portada pasa sus cuatro capítulos sola, por tiempo, y deja bajar en cualquier momento. Cada capítulo lleva un vídeo de fondo en `img/cine/video/` (y su recorte `-movil.mp4`). El del asador es el de San Roque, porque la foto es la misma. Pan, relleno y kebab son clips de Dreamina (Seedance 1.0 Fast) hechos a partir de su foto; los originales están en `../Vídeos/clips-ia/` y se convierten en bucle sin corte con `python preparar_videos.py`. Llevan la marca «AI» de Dreamina en una esquina.

## Por confirmar con el dueño

- Dirección y teléfono.
- Horario: los valores conservados en la ficha son de muestra; la web no anuncia apertura.
- Precios orientativos de la carta en Glovo, ingredientes y disponibilidad.
- Extras de muestra y suplementos.
- Alérgenos y posibles trazas.
- Fotos reales del local y de los platos: las actuales son ilustrativas.

## Comprobaciones

`node pruebas/revisar.mjs .` revisa HTML y enlaces. `node pruebas/asistente.mjs` prueba respuestas y precios sin instalar nada. `node pruebas/recorridos.mjs` comprueba escritorio, móvil, diálogos y animación con el navegador indicado en `CHROME` y puppeteer-core disponible.

`node pruebas/panel-demo.mjs <url>` prueba el panel de demostración de punta a punta (precio, alta, foto, aviso, ocultar un agotado y recuperar el original desde ambas pestañas) a 390 px. Con `ANCHO=320` repite las mismas acciones en el móvil más estrecho. Las imágenes nuevas están en `img/fotos/` (10) y `img/cine/` (3); los prompts están en `img/generacion.json`. Se convirtieron a WebP de calidad 80 con Pillow porque el FFmpeg instalado devolvió «acceso denegado».
