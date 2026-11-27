# Sitio muestra — Aura Chimeneas

Prototipo visual de la página web del proyecto de chimeneas decorativas de mesa en
Metepec. Sirve para mostrar la idea a la familia y a posibles clientes; **no vende nada**.

## Abrir

Lo más fácil: abre `index.html` con doble clic en Safari o Chrome.

Si se ve sin estilos (texto plano, sin colores), sírvelo localmente desde la raíz del
repositorio y abre http://127.0.0.1:8765/ :

```bash
python3 -m http.server 8765 --directory sitio-muestra-metepec
```

## Qué tiene la página

1. **Portada** con la ilustración de la chimenea de mesa.
2. **El concepto**: qué es Aura Chimeneas.
3. **La pieza**: diagrama de las cuatro partes (piedras, quemador certificado, aislante y
   contenedor) y ficha con medidas, materiales y precio por definir.
4. **Materiales e inspiración**: piedra de río, acero, tonos de barro y llama.
5. **Proceso**: Escuchar → Diseñar → Revisar → Lanzar, con el estado de cada paso.
6. **Frase** de la marca con la escena de noche.
7. **Contacto**: formulario de muestra y datos de contacto provisionales.

## Botón «Resaltar pendientes»

Abajo a la derecha. Pinta de amarillo todo lo que aún no está decidido (nombre del
modelo, medidas, precio, correo, WhatsApp, Instagram, aviso de privacidad e
ilustraciones que serán fotos). Úsenlo al revisar la página en familia.

## Archivos

- `index.html`: estructura y textos en español. Las ilustraciones son SVG dentro del
  mismo archivo (`<symbol id="chimenea">`).
- `styles.css`: paleta y tipografía de la marca como variables (`--arena`, `--barro`…),
  y diseño adaptable a móvil y escritorio.
- `script.js`: menú móvil, formulario de muestra y botón de pendientes.
- `assets/logo.png`: logotipo original (1254 px).
- `assets/logo-320.png`: versión ligera que usa la página.
- `assets/logo-oscuro.png` y `assets/logo-claro.png`: logotipo con fondo transparente
  para fondos claros y oscuros (redes sociales, documentos, impresos).

## Marca

Colores, tipografía, logotipo, tono y lista de pendientes están en el
[Manual de marca (PDF)](../marca/manual_de_marca_aura_chimeneas.pdf). La página y el
manual usan los mismos colores; si uno cambia, hay que cambiar el otro.

## Importante

- «Aura Chimeneas» es un nombre de muestra: hay que verificar su disponibilidad y
  registro en el IMPI antes de publicarlo.
- El producto aparece como **concepto en desarrollo**; no hay botón de compra ni precio.
- Las imágenes son ilustraciones propias y provisionales. No usen fotos de otras marcas
  o tiendas; cuando haya un prototipo revisado, usen fotos propias.
- El formulario es solo visual: no guarda ni envía datos. Antes de conectarlo a un
  servicio real hace falta publicar un aviso de privacidad.
- Las tipografías se cargan de Google Fonts; sin internet se ven letras de respaldo.
- Al cambiar `styles.css` o `script.js`, sube el número `?v=` en `index.html` para que
  el navegador no muestre la versión anterior.
