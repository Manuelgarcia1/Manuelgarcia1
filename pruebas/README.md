# Banco de pruebas T0

Se borra antes de publicar. Cada sección es una prueba P-xx del plan.

## P-01 picture con tema

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="p01-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="p01-light.svg">
  <img id="p01" src="p01-fallback.svg" alt="Prueba P-01: imagen según el tema, con respaldo violeta" width="600">
</picture>

## P-02 sufijos de modo

![Prueba P-02 imagen dark](p01-dark.svg#gh-dark-mode-only)
![Prueba P-02 imagen light](p01-light.svg#gh-light-mode-only)

## P-03 texto de 12 px

<img src="p03-trazos.svg" alt="P-03 trazos: texto de doce píxeles como paths" width="420" height="28"><br>
<img src="p03-fuente-textlength.svg" alt="P-03 fuente en base64 con textLength, doce píxeles" width="420" height="28"><br>
<img src="p03-fuente-libre.svg" alt="P-03 fuente en base64 sin textLength, doce píxeles" width="420" height="28"><br>
<img src="p03-sistema.svg" alt="P-03 fuente del sistema, doce píxeles" width="420" height="28">

## P-04 animación CSS en img

<img id="p04" src="p04-anim.svg" alt="P-04 animación CSS dentro de una imagen, con reposo por movimiento reducido" width="600" height="100">

## P-05 WebP animado contra GIF

<img id="p05w" src="p05-clip.webp" alt="P-05 clip en WebP animado de veinticuatro cuadros" width="480" height="270">
<img id="p05g" src="p05-clip.gif" alt="P-05 mismo clip en GIF de veinticuatro cuadros" width="480" height="270">

Con reposo por movimiento reducido (picture con imagen fija):

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="p05-estatico.png">
  <img src="p05-clip.webp" alt="P-05 clip en WebP animado con imagen fija cuando se pide movimiento reducido" width="480" height="270">
</picture>

## P-06 variantes mobile por media

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="p06-mobile-dark.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="p06-mobile-light.svg">
  <source media="(prefers-color-scheme: light)" srcset="p06-desktop-light.svg">
  <img id="p06" src="p06-desktop-dark.svg" alt="Prueba P-06: variante mobile o desktop según el ancho y el tema" width="600">
</picture>

## P-07 tarjetas de 392 px

<p><img class="p07" src="p07-tarjeta1.svg" alt="Prueba P-07 tarjeta uno de trescientos noventa y dos píxeles" width="392"> <img class="p07" src="p07-tarjeta2.svg" alt="Prueba P-07 tarjeta dos de trescientos noventa y dos píxeles" width="392"></p>

## P-08 video adjunto

Pendiente de Manuel: arrastrar un mp4 corto a esta línea al editar el archivo en la web.

## P-09 tres SVG animados

<img src="p09-anim1.svg" alt="P-09 primera animación CSS grande para medir el uso de procesador" width="830">
<img src="p09-anim2.svg" alt="P-09 segunda animación CSS grande para medir el uso de procesador" width="830">
<img src="p09-anim3.svg" alt="P-09 tercera animación CSS grande para medir el uso de procesador" width="830">
