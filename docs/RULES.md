# REGLAS NO NEGOCIABLES

## 1. Lectura obligatoria antes de implementar

- Siempre revisar `docs/PRD.md` y `docs/RULES.md` antes de proponer o ejecutar cambios.
- Ninguna implementación debe contradecir el alcance del MVP definido en el PRD.
- Si una idea no está en el PRD o cambia su intención, primero se debe consultar.

## 2. Modularidad obligatoria

- Todo desarrollo debe hacerse de forma modular.
- Cada módulo debe tener una responsabilidad clara y acotada.
- No se deben mezclar en un mismo archivo reglas de negocio, rutas, acceso a datos y lógica de presentación sin una razón fuerte.
- La modularidad debe mejorar claridad y mantenimiento, no agregar capas innecesarias.

## 3. Simplicidad por encima de sofisticación

- Para cada nueva implementación se deben evaluar al menos dos formas razonables de resolverla.
- Siempre se debe elegir la alternativa más simple que cumpla bien el objetivo.
- No se debe introducir complejidad pensando en problemas futuros no validados.
- Antes de agregar una nueva abstracción, dependencia o patrón, se debe justificar su beneficio real.

## 4. Nada de sobreingeniería

- No se debe construir infraestructura, arquitectura o seguridad avanzada si el MVP no la necesita.
- No se deben agregar capas ceremoniales solo para que el proyecto "se vea profesional".
- Si una solución simple resuelve el problema actual, esa solución tiene prioridad.
- Se debe evitar diseñar para escala, concurrencia o crecimiento que todavía no existe.

## 5. Decisiones con trade-offs explícitos

- Antes de implementar cambios importantes, se deben presentar las opciones disponibles.
- Cada opción debe explicar de forma clara qué se gana y qué se pierde.
- Si una decisión afecta arquitectura, seguridad, datos, experiencia de usuario o mantenibilidad, no debe ejecutarse sin validación previa.
- Cuando exista una opción rápida y una opción más robusta, se debe explicar el costo de cada una.

## 6. No asumir sin validar

- No se debe dar nada por hecho cuando falte contexto funcional o técnico relevante.
- Si una decisión puede cambiar comportamiento del producto, estructura del proyecto o esfuerzo de desarrollo, primero se debe consultar.
- Si hay ambigüedad, se debe detener la implementación y pedir confirmación.
- Hacer suposiciones pequeñas y reversibles es válido; hacer suposiciones estructurales no lo es.

## 7. Autorización antes de cambios importantes

- Antes de hacer cambios importantes, se debe pedir autorización explícita.
- Se considera cambio importante cualquiera de los siguientes:
- alterar arquitectura;
- agregar dependencias;
- cambiar modelo de datos;
- cambiar reglas de negocio;
- cambiar flujo de compra;
- cambiar autenticación o seguridad;
- afectar múltiples módulos.

## 8. Alineación con el MVP

- El foco actual es construir una tienda funcional, mantenible y lista para validar negocio.
- Todo lo que no aporte directamente al MVP debe posponerse.
- Si una funcionalidad pertenece más a una fase futura que al MVP, debe marcarse como pendiente en vez de implementarse ahora.

## 9. Prioridades técnicas del proyecto

- Claridad del código.
- Facilidad de mantenimiento.
- Entrega incremental.
- Baja complejidad operativa.
- Seguridad suficiente para producción básica.
- Posibilidad de evolucionar sin rehacer todo.

## 10. Prácticas obligatorias al proponer soluciones

- Explicar la solución en lenguaje claro.
- Indicar impacto técnico y funcional.
- Señalar riesgos si los hay.
- Decir si la propuesta respeta el PRD o si requiere modificarlo.
- Recomendar una opción principal cuando haya varias alternativas.

## 11. Criterio rector

- Primero resolver bien el problema real.
- Después optimizar.
- Nunca complicar el sistema antes de que el negocio lo exija.
