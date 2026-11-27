# AGENTS.md — ChimeneasEtanol

Guía para agentes de IA (Claude, Codex, Cursor, etc.) que trabajen en este repositorio.
**Todo el contenido del proyecto se escribe en español (México).**

## De qué trata el proyecto

Un negocio local y familiar de **chimeneas decorativas de mesa de bioetanol**, que arranca
en **Metepec, Estado de México**, con un presupuesto inicial menor a **USD 2,000**.
La meta es vender primero en Metepec / Valle de Toluca, después en todo México y, solo
más adelante, exportar.

El repositorio no es una aplicación de software: es la **documentación del negocio**
(manuales, hojas de trabajo) y un **sitio web de muestra** estático.

- Nombre de muestra de la marca: **Aura Chimeneas** (disponibilidad y registro ante el
  IMPI pendientes de verificar; no tratarlo como marca registrada).
- Etapa actual: **concepto en desarrollo / PMV**. No hay producto aprobado para la venta.

## Estructura del repositorio

| Archivo | Contenido |
|---|---|
| `README.md` | Resumen ejecutivo e índice de `manual.md` con enlaces a cada sección. |
| `manual.md` | Manual extenso, *Edición México 2026*: aranceles, importación, proveedores, finanzas, legal/fiscal, plan de 90 días, KPIs, checklists, glosario y fuentes. |
| `manual_negocio_chimeneas_bioetanol_es.md` | Guía sencilla con el enfoque de **fabricante por ensamble** (diseñar y armar la chimenea con componentes de distintos proveedores) y PMV en dos etapas. |
| `kit_inicio_negocio_bioetanol_es.md` | Hojas de trabajo para llenar: entrevistas a clientes, componentes y proveedores, revisión de prototipo, consultas en Metepec, costos por unidad, control de ensamble, incidentes y revisión semanal. |
| `sitio-muestra-metepec/` | Prototipo visual estático: `index.html`, `styles.css` (tokens de marca y estilos compartidos), `script.js` (menú móvil, formulario de muestra, botón de pendientes), `assets/logo.png` (original, 1254 px), `assets/logo-320.png` (versión ligera que usa el sitio) y `assets/logo-oscuro.png` / `assets/logo-claro.png` (transparentes, para fondos claros y oscuros). Ver su propio `README.md`. |
| `marca/` | Manual de marca: `manual_de_marca_aura_chimeneas.pdf` (12 páginas, A4 horizontal), el script que lo genera `generar_manual_marca.py` y las tipografías estáticas en `fuentes/` con sus licencias OFL. |

### Dos enfoques que conviven

- `manual.md` (más antiguo) recomienda **comprar a un distribuidor mexicano + preventa +
  una unidad de demostración**, y no importar un lote desde China con USD 2,000.
- `manual_negocio_chimeneas_bioetanol_es.md` y el kit (más recientes) plantean que la
  familia **diseñará y ensamblará** su propia chimenea, con un enfoque de seguridad más
  conservador (nada de vender ni hacer demostraciones con llama hasta que el producto
  completo esté revisado y probado por especialistas).

Si una tarea toca ambos enfoques, no elimines uno en favor del otro sin preguntar;
señala la diferencia y deja que la persona usuaria decida.

## Reglas de contenido (importantes)

1. **Idioma:** español de México, claro y sencillo. El público principal es la mamá del
   autor y su familia, no especialistas. Evita tecnicismos sin explicar; usa el glosario
   de `manual.md` cuando aparezca un término nuevo.
2. **Seguridad primero.** Es un producto con combustible líquido y llama real:
   - Nunca escribas instrucciones para fabricar, modificar o improvisar un **quemador**;
     siempre se usa un quemador diseñado para bioetanol y con documentación del fabricante.
   - No sugieras vender, prestar ni hacer demostraciones públicas antes de que el
     aparato completo esté revisado por personas competentes.
   - Para el PMV, **no vender ni enviar bioetanol** (ver Ley de Biocombustibles / SENER en
     `manual.md` §6).
3. **Tono orientativo.** Los documentos no sustituyen asesoría legal, fiscal, aduanal ni
   de certificación. Mantén los avisos existentes y no presentes como confirmado algo
   que no lo está (por ejemplo, la NOM aplicable al producto ensamblado).
4. **Cifras y regulación con fuente y fecha.** Al cambiar un dato regulatorio o de costos,
   incluye la fuente (DOF, SAT, ANAM, SENER, Secretaría de Economía, PROFECO, Ayuntamiento
   de Metepec) y la fecha de consulta. Datos sensibles al tiempo actuales:
   - Arancel (IGI) 35% para fracción 7321.82.02 / 7326.90.99, vigente desde 1/1/2026.
   - Tasa global de courier 33.5% para China desde 15/8/2025 (19% EE. UU./Canadá).
   - IVA 16%, DTA 0.8%.
   - Tipo de cambio supuesto: 18.5 MXN/USD.
   - Reglamento de la Ley de Biocombustibles (DOF 3/10/2025).
5. **Consistencia:** si cambias una cifra o recomendación, búscala también en
   `README.md`, `manual.md`, la guía y el kit, y actualiza todas las apariciones.
6. **Enlaces del README:** las anclas de `README.md` apuntan a encabezados de
   `manual.md` (con acentos). Si renombras un encabezado, actualiza el enlace.
7. **Formato Markdown:** encabezados numerados como en los manuales existentes, tablas
   para comparaciones y costos, casillas `- [ ]` para checklists, montos en `USD` o `$`
   (pesos) indicando siempre la moneda.

## Sistema de marca

La marca vive en dos lugares que deben coincidir:

- **Web:** el bloque `:root` al inicio de `sitio-muestra-metepec/styles.css`. Usa siempre
  los tokens (`var(--barro)`), nunca colores sueltos en hexadecimal.
- **Manual de marca (PDF):** `marca/manual_de_marca_aura_chimeneas.pdf`, generado por
  `marca/generar_manual_marca.py`. La paleta (`PALETA`) y los pendientes (`PENDIENTES`)
  están al inicio del script.

Si cambias un color, una tipografía o un pendiente, cambia **ambos** y vuelve a generar el
PDF. No edites el PDF a mano. Para generarlo (el Python 3.9 de macOS necesita
`reportlab==4.2.5`; las versiones nuevas piden 3.10+):

```bash
python3 -m venv /tmp/venv-marca && /tmp/venv-marca/bin/pip install "reportlab==4.2.5"
/tmp/venv-marca/bin/python marca/generar_manual_marca.py
```

Después revisa visualmente cada página (por ejemplo, convirtiéndolas a PNG con
`pypdfium2`): los textos largos pueden encimarse con otros elementos o salirse de la
página.

### Paleta

| Token | Hex | Uso |
|---|---|---|
| `--arena` | `#f4f0e8` | Fondo principal |
| `--hueso` | `#fbf9f4` | Tarjetas y superficies claras |
| `--piedra` | `#e6dfd1` | Fondo alterno |
| `--piedra-oscura` | `#b9b0a0` | Piedras en ilustraciones, bordes suaves |
| `--carbon` | `#23241e` | Texto principal y botones |
| `--olivo` | `#474a3b` | Bloques oscuros y barra de aviso |
| `--barro` | `#9a5137` | Acento sobre fondos claros (enlaces, cursivas) |
| `--brasa` | `#d9a17a` | Acento sobre olivo, **solo texto grande o detalles** |
| `--llama` | `#e9873f` | Únicamente en la llama de las ilustraciones |
| `--gris` | `#64645a` | Texto secundario sobre claros |
| `--gris-claro` | `#c9c7bb` | Texto secundario sobre olivo |

Contraste comprobado (WCAG): carbón/arena 13.8, gris/arena 5.3, barro/arena 5.1,
arena/olivo 8.0, gris-claro/olivo 5.4, hueso/barro 5.5, brasa/olivo 4.0 (por eso
brasa solo en texto grande). Si agregas un color, comprueba que el texto normal
llegue al menos a 4.5:1.

### Tipografía (Google Fonts)

- `--display` **Manrope**: títulos, con interletrado cerrado.
- `--texto` **DM Sans**: texto corrido. Tamaño mínimo 16 px; textos pequeños nunca
  menos de 12 px (el público incluye personas mayores).
- `--acento` **Instrument Serif** en cursiva: una o dos palabras dentro de los títulos
  (`<em>`) y números de pasos. No usarla para párrafos.
- Escala en tokens `--t-xs` a `--t-h1`; no inventar tamaños nuevos.

### Logotipo

- Llama sobre bandeja dentro de un círculo, negro sobre blanco (`assets/logo.png`).
- Sobre fondos claros se usa con `mix-blend-mode: multiply` (clase `.logo`); sobre
  olivo o carbón se invierte (`.oscuro .logo` o `.logo-claro`). No recolorear ni deformar.
- Para documentos, redes o impresos usa las versiones transparentes
  `assets/logo-oscuro.png` (carbón) y `assets/logo-claro.png` (arena).
- Espacio libre alrededor: media altura del círculo. Tamaño mínimo: 15 mm impreso o
  32 px en pantalla.
- Falta una versión vectorial (SVG) hecha por un diseñador; está en los pendientes.

### Pendientes (placeholders)

Todo lo que aún no está decidido se marca para que la familia lo vea de un vistazo:

- Texto: `<span class="pendiente">…</span>` (subrayado punteado).
- Imagen o bloque: clase `pendiente-bloque`.
- El botón flotante "Resaltar pendientes" los ilumina todos.

Pendientes actuales: nombre de marca (Aura Chimeneas es de muestra, falta revisar en el
IMPI), eslogan («Fuego con intención», provisional), logotipo vectorial, nombre del
modelo, medidas, precio, correo/dominio, WhatsApp, Instagram/Facebook, aviso de
privacidad, uso previsto confirmado por especialista y fotos reales del prototipo.
Al decidir uno: quita la clase en la web, actualízalo en esta lista y en `PENDIENTES`
del script del manual, y vuelve a generar el PDF.

### Voz y tono

Tuteo, frases cortas, palabras sencillas. Decimos «concepto en desarrollo», «quiero
recibir noticias», «chimenea decorativa de mesa», «quemador certificado para
bioetanol». Evitamos «comprar», «ya disponible», «calefacción» o «calienta tu casa»
(es decorativa), «hazla tú mismo», «100 % segura» y «llamas enormes». La tabla
completa está en la página 8 del manual de marca.

## Sitio de muestra (`sitio-muestra-metepec/`)

- HTML, CSS y JavaScript puros, sin dependencias ni proceso de build.
- `lang="es-MX"`; todos los textos visibles en español.
- Debe seguir mostrando que el producto es un **concepto en desarrollo, no disponible
  para la venta** (barra superior incluida).
- **No agregar botones de "Comprar", precios definitivos ni cobros.** Usar llamados como
  "Seguir el proyecto", "Quiero recibir noticias" o "Solicitar información".
- El formulario es solo visual (`script.js` evita el envío y valida correo y casilla de
  consentimiento). Si algún día se conecta a un servicio real, primero hace falta un
  **aviso de privacidad** publicado.
- **Imágenes:** ya no se usan fotos de terceros enlazadas desde otras tiendas (fallaban
  y no eran nuestras). Las escenas son ilustraciones SVG propias (`<symbol id="chimenea">`
  al inicio de `index.html`) marcadas como "Ilustración provisional". Cuando existan
  fotos reales del prototipo, guárdalas en `assets/` y reemplaza la ilustración.
- El diagrama de "La pieza" solo nombra las partes (piedras, quemador certificado,
  aislante, contenedor). No agregar detalles de construcción del quemador.
- Secciones: portada, concepto, la pieza (ficha), materiales, proceso (4 pasos con
  estado: En curso / Siguiente / Pendiente), frase, contacto y pie. Actualiza el estado
  de los pasos cuando avance el proyecto.
- Mantener el diseño adaptable a móvil (cortes en 960 px y 720 px) y la accesibilidad
  (`aria-*`, textos `alt`, foco visible, `prefers-reduced-motion` detiene la llama).
- Al cambiar `styles.css` o `script.js`, sube el número en `?v=` de `index.html` para que
  el navegador no muestre la versión vieja.
- Lo que debe tener la versión de interés vs. la de venta está en el kit, sección 7, y en
  la guía, sección 7.

## Flujo de trabajo

- No hay pruebas automatizadas ni linters. Para verificar el sitio, sírvelo localmente
  (abrir el archivo directo puede no cargar el CSS) y revísalo en ancho de móvil y de
  escritorio:
  `python3 -m http.server 8765 --directory sitio-muestra-metepec` → http://127.0.0.1:8765/
- Haz commits pequeños con mensajes descriptivos en español.
- No subas `.DS_Store` ni archivos con datos personales de clientes (las hojas del kit
  llenadas con nombres o teléfonos reales no deben ir al repositorio).
