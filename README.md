# Bohemia Floristería

**Sistema web para la gestión de pedidos personalizados y entregas en una floristería.**

Proyecto Fin de Curso de la asignatura **Aplicaciones Web**, Carrera de Software, 5.º nivel "A",
Universidad Técnica Estatal de Quevedo (UTEQ).
Docente: Ing. Palma Jaramillo Mario Andrés.

## Equipo

- Arteaga Alava Danela Dayana: estructura HTML5, formulario y JavaScript con la API
- Calle Delgado Kamila Annabella: estilos CSS, diseño responsivo y proyecto Django

## Descripción

Bohemia Floristería permite a los clientes de una floristería revisar el catálogo de arreglos,
registrar pedidos personalizados (arreglo, cantidad, fecha y dirección de entrega,
mensaje para la tarjeta y forma de pago) y consultar el equipo de repartidores.
Los pedidos se guardan en una base de datos y la floristería los administra desde
el panel de Django, donde cambia su estado (pendiente, en preparación, entregado).

## Tecnologías

| Capa | Tecnología |
|---|---|
| Frontend | HTML5 semántico, CSS3 (Grid, Flexbox, variables, mobile-first), JavaScript ES6+ |
| Backend | Python 3 y Django 5 (patrón Modelo-Vista-Plantilla) |
| Base de datos | SQLite (por defecto en Django) |
| API pública | JSONPlaceholder (`/users`) consumida con `fetch` y `async/await` |

## Estructura

```
bohemia/
├── index.html              # Página (se abre con Live Server)
├── css/estilos.css
├── js/app.js
├── img/
├── config/                 # Configuración del proyecto Django
├── tienda/                 # App: modelo Pedido, formulario, vista y plantilla
│   └── templates/tienda/index.html
├── manage.py
└── requirements.txt
```

Django toma los estilos, scripts e imágenes de las carpetas `css/`, `js/` e `img/`
(`STATICFILES_DIRS`), así Live Server y Django usan los mismos archivos.

## Cómo ejecutarlo

### Solo el frontend (Fases 1 a 3)

Abrir `index.html` en VS Code y pulsar **Go Live** (extensión Live Server).
La página se abre en `http://127.0.0.1:5500`.

### Con Django

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # usuario para el panel de administración
python manage.py runserver
```

- Sitio: <http://127.0.0.1:8000/>
- Panel de administración: <http://127.0.0.1:8000/admin/>

## Calidad

La página se audita con el validador HTML y el validador CSS del W3C, Lighthouse
(modo móvil, ventana de incógnito) y WAVE, y se prueba en 320 px, 768 px y 1280 px.
Los resultados antes y después de las correcciones están en el informe técnico.
