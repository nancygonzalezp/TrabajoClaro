# 5. Evaluación de accesibilidad

Versión revisada: rediseño de la Unidad 3 (`TrabajoClaro_Nueva_Experiencia.html`), en pantallas de 1280 px y 390 px. Referencia: WCAG 2.2 nivel AA (W3C, 2023). Los hallazgos se corrigieron en el mismo archivo, publicado como `../../index.html`, y se volvió a verificar.

## Técnicas

| Técnica | Cómo se aplicó | Datos |
| --- | --- | --- |
| Navegación por teclado | Tab, Mayús+Tab, Enter, Espacio, flechas y Escape en resumen, ficha, diálogo y formularios. | `axe_teclado_*.json`, clave `notas` |
| Contraste de color | Fórmula de WCAG sobre los colores del CSS (4,5:1 texto; 3:1 componentes y foco). | [`contraste.csv`](contraste.csv), `scripts/contraste.py` |
| Revisión automatizada | axe-core 4 en seis pantallas: resumen y ficha (escritorio y teléfono), diálogo y formulario de pago. | `axe_teclado_*.json`, clave `axe` |
| Pantalla de 320 px | Ancho equivalente a un zoom del 400 % (criterio 1.4.10). | [`../capturas/rediseno/movil_08_ficha_320px.png`](../capturas/rediseno/movil_08_ficha_320px.png) |

Los JSON se generan con `scripts/eval_accesibilidad.py`.

## Hallazgos y correcciones

| Técnica | Hallazgo | Criterio WCAG | Corrección |
| --- | --- | --- | --- |
| Teclado | El foco sale del diálogo con Tab, Escape no lo cierra y al cancelar el foco queda en el cuerpo de la página. | 2.4.3 | Tab queda dentro del diálogo, Escape lo cierra y el foco vuelve al botón de origen. |
| Teclado | «Deshacer» desaparece a los 6,5 s. | 2.2.1 | Permanece hasta cerrarlo con ✕. |
| Contraste | Gris secundario 4,18–4,50:1; botón verde 4,15:1; textos verdes 3,86:1. | 1.4.3 | #5b6b77 y #14756b (todos sobre 5:1). |
| Contraste | Indicador de foco 2,13:1. | 1.4.11 | #b45309 (5,02:1) y #f2c063 sobre azul (8,69:1). |
| axe-core | Etiqueta «Vista de usuario» visible: la clase `.sr` no estaba definida. | 1.3.1 | Clase definida (oculta a la vista, disponible para lectores). |
| axe-core | Barra de progreso con `aria-label` sin rol. | 4.1.2 | `role="progressbar"` con sus valores. |
| axe-core | La ficha salta de h1 a h3. | 1.3.1 | Las tarjetas usan h2. |
| axe-core | Dos campos deshabilitados sin etiqueta en el formulario de pago. | 1.3.1 / 4.1.2 | Etiquetas con `for` e `id`. |
| axe-core | Dos regiones complementarias sin nombre. | Buena práctica | `aria-label` en cada `aside`. |
| 320 px | La barra superior mide 388 px en 320 px. | 1.4.10 | Etiqueta y avatar ocultos en pantallas angostas. |

## Verificación posterior

- axe-core: 0 infracciones en las seis pantallas (`axe_teclado_despues_de_corregir.json`).
- Teclado: el foco permanece en el diálogo, Escape lo cierra y el foco vuelve al botón que lo abrió.
- 320 px: el ancho del documento es 320 px, sin desplazamiento horizontal.

Pendiente: prueba con lector de pantalla (TalkBack o VoiceOver).
