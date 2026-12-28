// =========================================================
// Bohemia Floristería - Interactividad (JavaScript ES6+)
// =========================================================

const API_REPARTIDORES = 'https://jsonplaceholder.typicode.com/users';

// ---------- Menú en celulares ----------
const botonMenu = document.querySelector('.menu-boton');
const menu = document.querySelector('#menu-principal');

botonMenu.addEventListener('click', () => {
  const abierto = menu.classList.toggle('abierto');
  botonMenu.setAttribute('aria-expanded', String(abierto));
  botonMenu.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
});

// ---------- Consumo de la API con fetch y async/await ----------
const botonRepartidores = document.querySelector('#btn-repartidores');
const estadoApi = document.querySelector('#estado-api');
const lista = document.querySelector('#lista-repartidores');

const crearTarjeta = (repartidor) => {
  const tarjeta = document.createElement('article');
  tarjeta.className = 'tarjeta';

  const nombre = document.createElement('h3');
  nombre.textContent = repartidor.name;

  const correo = document.createElement('p');
  correo.textContent = `Correo: ${repartidor.email}`;

  const telefono = document.createElement('p');
  telefono.textContent = `Teléfono: ${repartidor.phone}`;

  const zona = document.createElement('p');
  zona.textContent = `Zona de entrega: ${repartidor.address.city}`;

  tarjeta.append(nombre, correo, telefono, zona);
  return tarjeta;
};

const cargarRepartidores = async () => {
  estadoApi.classList.remove('error');
  estadoApi.textContent = 'Cargando repartidores...';
  botonRepartidores.disabled = true;
  lista.replaceChildren();

  try {
    const respuesta = await fetch(API_REPARTIDORES);

    if (!respuesta.ok) {
      throw new Error(`Error HTTP ${respuesta.status}`);
    }

    const repartidores = await respuesta.json();
    repartidores.forEach((repartidor) => lista.append(crearTarjeta(repartidor)));
    estadoApi.textContent = `Se encontraron ${repartidores.length} repartidores.`;
  } catch (error) {
    estadoApi.classList.add('error');
    estadoApi.textContent = 'No se pudieron cargar los repartidores. Revisa tu conexión e inténtalo de nuevo.';
    console.warn('Fallo al consultar la API:', error.message);
  } finally {
    botonRepartidores.disabled = false;
  }
};

botonRepartidores.addEventListener('click', cargarRepartidores);

// ---------- Formulario de pedido ----------
// La validación la hace el navegador (required, pattern, min, max).
// El evento submit solo se dispara cuando todos los campos son válidos.
const formulario = document.querySelector('#form-pedido');
const estadoPedido = document.querySelector('#estado-pedido');

// En la versión con Django (data-servidor) el formulario se envía al servidor,
// que vuelve a validar los datos y guarda el pedido en la base de datos.
if (!formulario.dataset.servidor) {
  formulario.addEventListener('submit', (evento) => {
    evento.preventDefault();
    const datos = new FormData(formulario);
    estadoPedido.textContent = `Gracias, ${datos.get('nombre')}. Tu pedido fue registrado para el ${datos.get('fecha_entrega')}.`;
    formulario.reset();
  });
}
