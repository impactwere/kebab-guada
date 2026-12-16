# Kebab Guada

Prototipo informativo de ImpactWere para enseñar al local. No es su web oficial: no recibe pedidos ni se conecta a un panel.

Para cambiar la carta, edita **ficha.json** y ejecuta `python construir.py` (Python 3.12+ y Pillow). Se actualizan `index.html` y `ficha.js`; no edites sus datos generados a mano. Para verla: `python pruebas/servidor.py . 8795` y abre `http://127.0.0.1:8795`.

## Por confirmar con el dueño

- Dirección y teléfono.
- Horario: los valores conservados en la ficha son de muestra; la web no anuncia apertura.
- Precios orientativos de la carta en Glovo, ingredientes y disponibilidad.
- Extras de muestra y suplementos.
- Alérgenos y posibles trazas.
- Fotos reales del local y de los platos: las actuales son ilustrativas.

## Comprobaciones

`node pruebas/revisar.mjs .` revisa HTML y enlaces. `node pruebas/asistente.mjs` prueba respuestas y precios sin instalar nada. `node pruebas/recorridos.mjs` comprueba escritorio, móvil, diálogos y animación con el navegador indicado en `CHROME` y puppeteer-core disponible.

Las pruebas antiguas del panel se retiraron al eliminar esa función. Las imágenes nuevas están en `img/fotos/` (10) y `img/cine/` (3); los prompts están en `img/generacion.json`. Se convirtieron a WebP de calidad 80 con Pillow porque el FFmpeg instalado devolvió «acceso denegado».
