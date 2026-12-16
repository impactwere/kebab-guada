/* Kebab Guada: carga exclusivamente la carta estática generada desde ficha.json. */
(() => {
  'use strict';
  window.KG_FOTO = (f) => !f ? 'img/icono.svg' : `img/${f}.webp`;
  for (const src of ['carta.js', 'asistente.js']) {
    const script = document.createElement('script');
    script.src = src; script.async = false; document.body.append(script);
  }
})();
