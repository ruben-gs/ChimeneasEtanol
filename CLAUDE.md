# CLAUDE.md — ChimeneasEtanol

Las instrucciones completas del proyecto están en `AGENTS.md` (compartidas con otros
agentes de IA). Léelas y síguelas:

@AGENTS.md

## Notas adicionales para Claude

- Responde y escribe todo en **español de México**, con lenguaje sencillo: el proyecto es
  el negocio familiar de la mamá del autor.
- Antes de editar una cifra, norma o recomendación, búscala en todos los documentos
  (`grep -rn`) para mantenerlos consistentes.
- Si una petición implica vender, encender o demostrar una chimenea, o manejar
  bioetanol, recuerda las reglas de seguridad de `AGENTS.md` y menciona qué revisión
  profesional falta.
- Si actualizas datos regulatorios, verifica la fuente oficial vigente en lugar de
  confiar en la memoria, y anota la fecha de consulta.
- Para revisar el sitio, arranca el servidor desde Bash en segundo plano
  (`python3 -m http.server 8765 --bind 127.0.0.1` dentro de `sitio-muestra-metepec/`)
  y abre http://127.0.0.1:8765/ en el navegador integrado. El lanzador `preview_start`
  con `.claude/launch.json` falla aquí porque macOS no le da acceso a la carpeta
  Escritorio, y abrir el archivo con `file://` muestra una copia sin CSS.
- Con tamaño de ventana emulado, las capturas pueden quedarse atrasadas o salir en
  blanco; confirma con `javascript_tool` (por ejemplo `elementFromPoint`) antes de
  suponer que falta contenido.
- Al editar estilos, usa los tokens de `styles.css` y sube el `?v=` en `index.html`.
- Para elementos aún no decididos, usa las clases `pendiente` / `pendiente-bloque`
  y actualiza la lista de pendientes en `AGENTS.md`.
- Cualquier cambio de marca (color, tipografía, pendiente) va en `styles.css` **y** en
  `marca/generar_manual_marca.py`; regenera el PDF y revisa cada página como imagen
  (con `pypdfium2` en un entorno temporal) antes de darlo por terminado.
- En el diagrama de «La pieza», en móvil se ocultan los textos del SVG y se muestra la
  lista `.leyenda`; si cambias una parte, cámbiala en los dos lugares.
