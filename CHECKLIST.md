# CHECKLIST MAESTRA DEL PROYECTO

## Cómo usar este documento

- Marcar con `[x]` lo terminado.
- Dejar con `[ ]` lo pendiente.
- No saltar bloques sin validar dependencias.
- Si una tarea cambia alcance, revisar primero `docs/PRD.md` y `docs/RULES.md`.
- Si aparece una tarea nueva fuera del MVP, agregarla al final como pendiente futura, no mezclarla con el bloque actual.

## Estado general

- [ ] Bloque 1 - Base del proyecto
- [ ] Bloque 2 - Modelo de datos y migraciones
- [ ] Bloque 3 - Catálogo público
- [ ] Bloque 4 - Carrito
- [ ] Bloque 5 - Checkout con Stripe
- [ ] Bloque 6 - Órdenes
- [ ] Bloque 7 - Autenticación admin
- [ ] Bloque 8 - Panel admin de productos y categorías
- [ ] Bloque 9 - Gestión de stock y órdenes
- [ ] Bloque 10 - Seguridad mínima
- [ ] Bloque 11 - Testing y validación
- [ ] Bloque 12 - Preparación de despliegue

## Bloque 1 - Base del proyecto

- [ ] Confirmar estructura del proyecto alineada con el PRD.
- [ ] Crear estructura modular inicial por dominios.
- [ ] Configurar archivo principal de aplicación Flask.
- [ ] Configurar `config.py` y carga de variables de entorno.
- [ ] Configurar extensiones base.
- [ ] Definir dependencias iniciales en `requirements.txt`.
- [ ] Crear `.env.example` con variables mínimas del proyecto.
- [ ] Configurar carpeta de templates y estáticos.
- [ ] Crear layout base del sitio.
- [ ] Verificar que la aplicación levante sin errores.

## Bloque 2 - Modelo de datos y migraciones

- [ ] Definir modelos de `products`, `categories`, `orders`, `order_items` y `admins`.
- [ ] Definir relaciones entre tablas.
- [ ] Agregar campos mínimos de auditoría (`created_at`, `updated_at` donde aplique).
- [ ] Configurar Flask-SQLAlchemy.
- [ ] Configurar Flask-Migrate.
- [ ] Crear migración inicial.
- [ ] Aplicar migración inicial.
- [ ] Validar que la base de datos quede consistente.
- [ ] Crear datos semilla mínimos si hacen falta para desarrollo.

## Bloque 3 - Catálogo público

- [ ] Crear ruta de home.
- [ ] Crear listado de productos.
- [ ] Mostrar solo productos activos.
- [ ] Crear vista de detalle de producto.
- [ ] Crear filtro por categoría.
- [ ] Crear búsqueda por nombre.
- [ ] Mostrar precio, imagen, descripción y stock.
- [ ] Definir comportamiento cuando un producto no existe o está inactivo.
- [ ] Validar navegación completa del catálogo.

## Bloque 4 - Carrito

- [ ] Definir si el carrito se guardará en `localStorage` o sesión.
- [ ] Implementar agregar producto al carrito.
- [ ] Implementar eliminar producto del carrito.
- [ ] Implementar actualizar cantidades.
- [ ] Mostrar resumen de carrito.
- [ ] Validar que no se agreguen cantidades inválidas.
- [ ] Validar comportamiento cuando el producto no tiene stock suficiente.
- [ ] Validar persistencia del carrito entre páginas.

## Bloque 5 - Checkout con Stripe

- [ ] Configurar claves de Stripe en entorno local.
- [ ] Crear servicio para generar sesión de Stripe Checkout.
- [ ] Crear endpoint para iniciar checkout.
- [ ] Mapear productos y cantidades del carrito al checkout.
- [ ] Validar stock antes de crear la sesión de pago.
- [ ] Crear página de éxito.
- [ ] Crear página de cancelación.
- [ ] Probar flujo básico de redirección a Stripe.

## Bloque 6 - Órdenes

- [ ] Definir estados iniciales de orden.
- [ ] Crear lógica para registrar órdenes.
- [ ] Crear lógica para registrar items de la orden.
- [ ] Guardar referencia de `stripe_session_id`.
- [ ] Decidir si la orden se crea antes del pago o solo tras confirmación del webhook.
- [ ] Garantizar que la orden pagada quede registrada una sola vez.
- [ ] Descontar stock según la política definida.
- [ ] Validar consistencia entre pago, orden y stock.

## Bloque 7 - Webhook de Stripe

- [ ] Crear endpoint `POST /webhooks/stripe`.
- [ ] Verificar firma del webhook.
- [ ] Procesar evento de pago exitoso.
- [ ] Confirmar o crear orden tras pago válido.
- [ ] Evitar duplicidad por reintentos del webhook.
- [ ] Registrar errores de integración.
- [ ] Probar webhook localmente.

## Bloque 8 - Autenticación admin

- [ ] Definir modelo y flujo de login admin.
- [ ] Implementar hash seguro de contraseña.
- [ ] Crear login con sesión.
- [ ] Crear logout.
- [ ] Proteger rutas administrativas.
- [ ] Definir manejo de sesión expirada.
- [ ] Crear usuario administrador inicial.
- [ ] Validar acceso no autorizado al panel.

## Bloque 9 - Panel admin de productos y categorías

- [ ] Crear dashboard admin básico.
- [ ] Crear listado de productos en admin.
- [ ] Crear formulario de nuevo producto.
- [ ] Crear edición de producto.
- [ ] Crear eliminación o desactivación de producto.
- [ ] Crear gestión básica de categorías.
- [ ] Validar formularios del panel.
- [ ] Mostrar mensajes de éxito y error.

## Bloque 10 - Gestión de stock y órdenes

- [ ] Permitir ajuste manual de stock desde admin.
- [ ] Mostrar stock actual por producto.
- [ ] Crear listado de órdenes.
- [ ] Mostrar detalle básico de cada orden.
- [ ] Permitir actualización de estado operativo de la orden.
- [ ] Validar que cambios manuales no rompan consistencia de stock.

## Bloque 11 - Seguridad mínima

- [ ] Configurar CSRF en formularios administrativos.
- [ ] Validar inputs sensibles en backend.
- [ ] Manejar secretos solo con variables de entorno.
- [ ] Configurar cookies seguras para producción.
- [ ] Definir páginas o respuestas para errores comunes.
- [ ] Registrar errores críticos.
- [ ] Revisar que no queden credenciales hardcodeadas.

## Bloque 12 - Testing y validación

- [ ] Probar catálogo público.
- [ ] Probar detalle de producto.
- [ ] Probar carrito.
- [ ] Probar checkout.
- [ ] Probar webhook.
- [ ] Probar login admin.
- [ ] Probar CRUD de productos.
- [ ] Probar CRUD de categorías.
- [ ] Probar listado de órdenes.
- [ ] Probar actualización de stock.
- [ ] Probar manejo de errores básicos.
- [ ] Documentar bugs encontrados y resueltos.

## Bloque 13 - Preparación de despliegue

- [ ] Revisar variables de entorno requeridas.
- [ ] Confirmar configuración para producción.
- [ ] Confirmar uso de HTTPS en despliegue.
- [ ] Preparar base de datos objetivo para entorno productivo.
- [ ] Revisar logs y errores principales.
- [ ] Hacer checklist final de salida.

## Pendientes fuera del MVP

- [ ] PostgreSQL para producción.
- [ ] Cupones.
- [ ] Dashboard de métricas.
- [ ] Reportes.
- [ ] Emails transaccionales.
- [ ] API REST más completa.
- [ ] Docker.
- [ ] Redis.
- [ ] Celery.
- [ ] Roles administrativos múltiples.

## Cierre de iteración

- [ ] Confirmar qué tareas quedaron terminadas.
- [ ] Confirmar qué tareas quedaron bloqueadas.
- [ ] Confirmar siguiente bloque a ejecutar.
- [ ] Actualizar PRD o reglas si cambió una decisión importante.
