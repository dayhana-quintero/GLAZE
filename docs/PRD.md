# PRD - Plataforma E-Commerce con Flask + Stripe

## 1. Nombre del proyecto

Glaze Commerce

## 2. Propósito del documento

Definir un MVP de e-commerce pequeño y mantenible, orientado a vender productos de forma confiable sin introducir complejidad prematura en arquitectura, infraestructura o procesos operativos.

Este PRD prioriza:

- tiempo de salida a producción;
- claridad de implementación;
- facilidad de mantenimiento;
- base suficiente para crecer sin sobrediseñar.

## 3. Objetivo del producto

Construir una tienda en línea funcional con:

- catálogo público;
- detalle de producto;
- carrito;
- checkout con Stripe;
- panel administrativo básico.

El objetivo del MVP no es crear una plataforma enterprise, sino validar operación comercial real con una base técnica ordenada.

## 4. Objetivos del negocio

- Publicar productos y venderlos en línea.
- Permitir a un administrador gestionar catálogo y órdenes.
- Confirmar pagos de forma confiable mediante Stripe.
- Mantener una operación simple de desplegar y operar.

## 5. Usuarios

### Cliente

Puede:

- navegar el catálogo;
- buscar productos;
- filtrar por categoría;
- ver detalle de producto;
- agregar productos al carrito;
- pagar con Stripe;
- ver confirmación de compra.

No requiere autenticación en el MVP.

### Administrador

Puede:

- iniciar sesión;
- crear, editar y eliminar productos;
- gestionar categorías;
- ver órdenes;
- actualizar el estado de una orden;
- ajustar stock.

## 6. Alcance del MVP

### Incluido

- storefront público server-rendered con Flask;
- catálogo de productos;
- categorías;
- búsqueda simple;
- carrito en `localStorage` o sesión;
- checkout con Stripe Checkout;
- webhook para confirmar pago;
- creación de órdenes;
- panel administrativo con autenticación por sesión;
- CRUD de productos;
- CRUD de categorías;
- actualización simple de stock;
- listado de órdenes;
- validaciones backend;
- variables de entorno;
- migraciones de base de datos;
- pruebas básicas de flujos críticos.

### Excluido del MVP

- JWT para el panel admin;
- frontend desacoplado;
- roles avanzados;
- cupones;
- dashboard de métricas;
- analítica avanzada;
- notificaciones por email;
- Redis;
- Celery;
- Docker obligatorio;
- arquitectura distribuida;
- API pública completa;
- multi-admin complejo;
- auditoría avanzada de inventario.

## 7. Requerimientos funcionales

### Catálogo público

- Mostrar productos activos.
- Permitir búsqueda por nombre.
- Permitir filtro por categoría.
- Mostrar detalle de producto con precio, imagen, descripción y stock disponible.

### Carrito

- Agregar y remover productos.
- Ajustar cantidades.
- Persistir temporalmente el carrito en el navegador.
- Validar stock al iniciar checkout.

### Checkout

- Crear sesión de pago en Stripe.
- Redirigir al usuario a Stripe Checkout.
- Confirmar pago vía webhook.
- Registrar orden solo cuando el pago sea válido.
- Mostrar página de éxito o cancelación.

### Panel administrativo

- Login con email y contraseña.
- Crear, editar, publicar o despublicar productos.
- Crear y editar categorías.
- Ajustar stock manualmente.
- Ver órdenes con estado y total.
- Cambiar estado operativo de la orden cuando aplique.

## 8. Requerimientos no funcionales

- El sistema debe ser simple de mantener por un equipo pequeño.
- La arquitectura debe favorecer modularidad, no complejidad innecesaria.
- La aplicación debe poder migrar más adelante de SQLite a PostgreSQL sin reescritura completa.
- Los errores críticos deben registrarse.
- Las claves y secretos deben vivir fuera del código fuente.
- El panel admin debe estar protegido con autenticación y validación de permisos.

## 9. Stack tecnológico

- Python
- Flask
- Jinja2
- HTML
- CSS
- Bootstrap 5
- JavaScript vanilla
- SQLite en desarrollo y primera versión simple
- Stripe

## 10. Decisiones técnicas

### Enfoque de arquitectura

Se usará una arquitectura modular por dominios, no una Clean Architecture completa desde el día uno.

La organización del código debe separar:

- rutas;
- servicios;
- modelos o acceso a datos;
- plantillas;
- utilidades compartidas.

Esto da suficiente orden para crecer sin introducir capas ceremoniales como DTOs, casos de uso e interfaces abstractas en todos los módulos.

### Frontend

El frontend será server-rendered con Flask y plantillas Jinja.

JavaScript se usará solo donde aporte valor claro:

- carrito;
- interacciones de admin;
- llamadas puntuales a endpoints.

No se implementará un frontend desacoplado en el MVP.

### Autenticación administrativa

El panel admin usará autenticación basada en sesión y contraseña hasheada.

JWT no forma parte del MVP porque agrega complejidad sin beneficio claro en una aplicación server-rendered.

## 11. Estructura sugerida del proyecto

```text
ecommerce/
├── app/
│   ├── admin/
│   │   ├── routes.py
│   │   ├── services.py
│   │   └── templates/
│   ├── catalog/
│   │   ├── routes.py
│   │   ├── services.py
│   │   └── templates/
│   ├── orders/
│   │   ├── routes.py
│   │   └── services.py
│   ├── payments/
│   │   ├── routes.py
│   │   └── stripe_service.py
│   ├── auth/
│   │   ├── routes.py
│   │   └── services.py
│   ├── models/
│   ├── templates/
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── img/
│   ├── extensions.py
│   ├── config.py
│   └── app.py
├── migrations/
├── tests/
├── requirements.txt
├── run.py
└── README.md
```

## 12. Modelo de datos inicial

### `products`

- `id`
- `name`
- `slug`
- `description`
- `price`
- `stock`
- `image_url`
- `category_id`
- `is_active`
- `created_at`
- `updated_at`

### `categories`

- `id`
- `name`
- `slug`
- `created_at`

### `orders`

- `id`
- `customer_name`
- `customer_email`
- `total`
- `status`
- `stripe_session_id`
- `created_at`

### `order_items`

- `id`
- `order_id`
- `product_id`
- `quantity`
- `price`
- `subtotal`

### `admins`

- `id`
- `name`
- `email`
- `password_hash`
- `created_at`

## 13. Flujos principales

### Flujo de compra

1. El cliente entra al catálogo.
2. Busca o filtra productos.
3. Agrega productos al carrito.
4. Inicia checkout.
5. El sistema valida stock y crea una sesión en Stripe.
6. Stripe procesa el pago.
7. El webhook confirma el pago.
8. El sistema crea o confirma la orden y descuenta stock.
9. El cliente ve la pantalla de éxito.

### Flujo administrativo

1. El administrador inicia sesión.
2. Accede al panel.
3. Gestiona productos, categorías y stock.
4. Revisa órdenes.
5. Actualiza estados operativos cuando corresponda.

## 14. Endpoints iniciales

### Público

- `GET /`
- `GET /products`
- `GET /products/<slug>`
- `GET /categories/<slug>`
- `POST /checkout`
- `GET /checkout/success`
- `GET /checkout/cancel`
- `POST /webhooks/stripe`

### Admin

- `GET /admin/login`
- `POST /admin/login`
- `POST /admin/logout`
- `GET /admin`
- `GET /admin/products`
- `GET /admin/products/new`
- `POST /admin/products`
- `GET /admin/products/<id>/edit`
- `POST /admin/products/<id>/edit`
- `POST /admin/products/<id>/delete`
- `GET /admin/categories`
- `POST /admin/categories`
- `GET /admin/orders`
- `POST /admin/orders/<id>/status`

## 15. Reglas de negocio

- No se puede vender un producto sin stock disponible.
- El precio debe ser positivo.
- Un producto inactivo no debe aparecer en el catálogo público.
- La orden solo se considera pagada cuando Stripe lo confirma.
- El stock se debe actualizar solo después de confirmación válida de pago o según la política definida en implementación.

## 16. Seguridad mínima requerida

- Hash de contraseñas con librería segura.
- Protección CSRF en formularios administrativos.
- Validación server-side en todas las operaciones sensibles.
- Uso de variables de entorno para secretos.
- Verificación de firma del webhook de Stripe.
- Cookies de sesión seguras en producción.
- HTTPS en despliegue productivo.

`Rate limiting` puede agregarse si el despliegue público lo requiere, pero no bloquea el MVP.

## 17. Variables de entorno

```env
SECRET_KEY=
DATABASE_URL=
STRIPE_SECRET_KEY=
STRIPE_PUBLIC_KEY=
STRIPE_WEBHOOK_SECRET=
ADMIN_EMAIL=
ADMIN_PASSWORD=
```

## 18. Librerías recomendadas

- `Flask`
- `Flask-SQLAlchemy`
- `Flask-Migrate`
- `Flask-WTF`
- `Flask-Login` o manejo de sesión equivalente
- `python-dotenv`
- `stripe`
- `bcrypt` o `werkzeug.security`

## 19. Criterios de éxito del MVP

- Un administrador puede crear productos y categorías sin intervención técnica.
- Un cliente puede completar una compra de punta a punta.
- El pago queda reflejado correctamente en una orden.
- El stock no queda en estado inconsistente después del pago.
- El sistema puede mantenerse sin refactorización mayor inmediata.

## 20. Roadmap recomendado

### Fase 1

- configuración del proyecto;
- modelos base;
- catálogo;
- categorías;
- vistas públicas.

### Fase 2

- carrito;
- checkout con Stripe;
- webhook;
- órdenes.

### Fase 3

- login admin;
- CRUD de productos;
- gestión de categorías;
- stock;
- listado de órdenes.

### Fase 4

- hardening;
- pruebas adicionales;
- mejoras UX;
- preparación de despliegue.

## 21. Evolución posterior al MVP

Solo después de validar uso real:

- PostgreSQL para producción;
- cupones;
- reportes;
- dashboard;
- emails transaccionales;
- API REST más completa;
- Docker;
- Redis;
- tareas asíncronas con Celery;
- múltiples roles administrativos.

## 22. Principio rector

La prioridad es construir una tienda funcional, clara y mantenible.

No se agregará complejidad arquitectónica, de infraestructura o de seguridad avanzada salvo que exista una necesidad real demostrable por volumen, operación o negocio.
