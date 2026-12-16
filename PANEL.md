# Panel de gestión de la carta (Kebab Guada)

**Dirección:** https://impactwere.com/kebab-guada/panel/ (enlazado desde la franja de arriba de la web, porque es una demostración).

Sale del panel de Kebab San Roque (`../../Kebab_San_Roque/WEB_kebab-san-roque/gestion-*/`, ver su `PANEL.md`): el dueño cambia
platos, precios, precio de antes (tachado), una etiqueta, foto, descripción, alérgenos, extras, el orden, y oculta lo agotado.

## Modo demostración (el que está publicado)

- `panel/demo.js` hace de Supabase: no hay que entrar y la carta se guarda en **este navegador** (localStorage `kg-demo`).
- La web (`viva.js`) lee lo mismo: al pulsar «Guardar y publicar», la web abierta en otra pestaña cambia al momento, y enseña un
  aviso «carta cambiada desde el panel de demostración» con un botón para volver a la original.
- Las fotos se guardan pequeñas (420 px) dentro de la carta; si se llena el navegador, el panel lo dice.
- No hay servidor ni cuentas: cada persona que lo prueba tiene su propia carta de prueba. Nunca datos reales.

## Pasar a producción (si el local lo contrata)

1. Copiar `supabase/instalar.sql` y `gestion-*/supabase.js` de Kebab San Roque; crear el proyecto de Supabase (UE) y seguir los
   pasos 1–6 del `PANEL.md` de San Roque (MFA TOTP, alta cerrada, tabla `admins`).
2. En `panel/index.html`, cambiar `<script src="demo.js">` por `<script src="supabase.js">`.
3. En `conexion.js`, `url` y `clave` (solo la **anon**). La web deja de leer la demo y lee Supabase.
4. Quitar el enlace al panel de la franja de la web y añadir `noindex`/`no-referrer` como en San Roque.
