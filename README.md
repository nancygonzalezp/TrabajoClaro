# TrabajoClaro

Seguimiento de trabajos y pagos para trabajadores independientes y sus clientes.

Trabajo grupal de Interacción Humano Computador, Ingeniería en Informática, Universidad Mayor.

**Integrantes:** Martina Alarcón y Nancy González

- **Unidad 2:** Modelos conceptuales, interfaces y prototipo navegable.
- **Unidad 3:** Evaluación de usabilidad, experiencia de usuario y accesibilidad, y rediseño a partir de evidencia.

## Enlaces

- Prototipo publicado: https://trabajoclaro-git-main-npgp.vercel.app/
- Informes:

## Organización del repositorio

| Carpeta o archivo | Contenido |
| --- | --- |
| `index.html` | Prototipo vigente: versión rediseñada en la Unidad 3, con las correcciones de accesibilidad. |
| `versiones/unidad2/index.html` | Prototipo de la Unidad 2, usado en la evaluación heurística. Se conserva para comparar. |
| `docs/` | Informes de las Unidades 2 y 3 en PDF. |
| `evaluacion/` | Planificación, evaluación heurística, prueba con usuarios, métricas, accesibilidad, análisis, priorización y rediseño. |

## Prototipo

Cada versión es un solo archivo HTML, sin dependencias. Para probarla sin internet, descarga el archivo y ábrelo en el navegador.

### Qué permite hacer // Versión actual 

- Ver un resumen con trabajos activos, solicitudes pendientes y saldo total.
- Buscar y filtrar trabajos: todos, esperando respuesta y con saldo.
- Crear un trabajo y enviar la propuesta al cliente.
- Cambiar entre la vista del trabajador y la del cliente. Es una simulación: ambas se usan en el mismo dispositivo.
- Aceptar o rechazar acuerdos y adicionales, con un diálogo de confirmación que muestra cómo queda el saldo.
- Registrar pagos parciales. Se bloquean los montos mayores al saldo y las fechas futuras, y el último pago se puede deshacer.
- Marcar el avance (acordado, en curso, entregado) por separado del pago.
- Ver «Pago vencido» cuando la fecha de pago pasó y queda saldo.
- Consultar la actividad y exportar o importar un respaldo en JSON.

### Reglas de cálculo

- Total confirmado = monto base aceptado + adicionales aceptados
- Saldo = total confirmado − pagos registrados
- Un adicional pendiente no suma al total.

Los datos se guardan en el navegador (localStorage). Fuera del alcance: inicio de sesión, pagos reales y mensajería.

## Cambios de la Unidad 3

| Cambio | Origen |
| --- | --- |
| Diálogo de confirmación al aceptar o rechazar, avanzar y restablecer | Evaluación heurística (control y libertad) y ejercicio de usuarios |
| Saldo si aceptas / si rechazas antes de decidir un adicional | Ejercicio de usuarios (duda sobre el adicional) |
| Saldo, total y pagado separados del avance | Ejercicio de usuarios (entrega ≠ pago) |
| «Pago vencido» y validación de fechas | Evaluación heurística (visibilidad y prevención de errores) |
| Filtro «Esperando al cliente» en la vista trabajador | Evaluación heurística (consistencia) |
| Diálogo accesible con teclado, «Deshacer» sin límite de tiempo, contraste corregido | Evaluación de accesibilidad |
