// Menú móvil
const menuBoton = document.querySelector('.menu-boton');
const menu = document.querySelector('#menu');

if (menuBoton && menu) {
  const cerrarMenu = () => {
    menuBoton.setAttribute('aria-expanded', 'false');
    menuBoton.setAttribute('aria-label', 'Abrir menú');
    menu.classList.remove('abierto');
  };
  menuBoton.addEventListener('click', () => {
    const abierto = menuBoton.getAttribute('aria-expanded') === 'true';
    menuBoton.setAttribute('aria-expanded', String(!abierto));
    menuBoton.setAttribute('aria-label', abierto ? 'Abrir menú' : 'Cerrar menú');
    menu.classList.toggle('abierto', !abierto);
  });
  menu.querySelectorAll('a').forEach((enlace) => enlace.addEventListener('click', cerrarMenu));
}

// Formulario de muestra: no guarda ni envía datos
const formulario = document.querySelector('#formulario-interes');
if (formulario) {
  formulario.addEventListener('submit', (evento) => {
    evento.preventDefault();
    const mensaje = document.querySelector('#mensaje-form');
    if (!formulario.correo.value.includes('@')) {
      mensaje.textContent = 'Escribe un correo válido, por ejemplo nombre@correo.com.';
      formulario.correo.focus();
      return;
    }
    if (!formulario.acepto.checked) {
      mensaje.textContent = 'Marca la casilla para aceptar que te escribamos.';
      return;
    }
    mensaje.textContent = 'Gracias. En esta muestra no se envían ni se guardan datos.';
    formulario.reset();
  });
}

// Botón "Resaltar pendientes": marca todo lo que falta definir
const botonPendientes = document.querySelector('#boton-pendientes');
if (botonPendientes) {
  const aplicar = (activo) => {
    document.body.classList.toggle('ver-pendientes', activo);
    botonPendientes.setAttribute('aria-pressed', String(activo));
    botonPendientes.textContent = activo ? 'Ocultar pendientes' : 'Resaltar pendientes';
  };
  let guardado = false;
  try { guardado = localStorage.getItem('aura-pendientes') === '1'; } catch (e) { /* sin almacenamiento */ }
  aplicar(guardado);
  botonPendientes.addEventListener('click', () => {
    const activo = !document.body.classList.contains('ver-pendientes');
    aplicar(activo);
    try { localStorage.setItem('aura-pendientes', activo ? '1' : '0'); } catch (e) { /* sin almacenamiento */ }
  });
}

// Guía de marca: copiar el código de un color
document.querySelectorAll('[data-copiar]').forEach((boton) => {
  boton.addEventListener('click', async () => {
    const valor = boton.dataset.copiar;
    const etiqueta = boton.querySelector('.copiado');
    try {
      await navigator.clipboard.writeText(valor);
      if (etiqueta) etiqueta.textContent = 'Copiado';
    } catch (e) {
      if (etiqueta) etiqueta.textContent = valor;
    }
    setTimeout(() => { if (etiqueta) etiqueta.textContent = ''; }, 1600);
  });
});
