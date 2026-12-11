# 2. Evaluación heurística

Versión revisada: `versiones/unidad2/index.html`, en las vistas de trabajador y cliente, en una pantalla de 390 × 844 px. Severidad: 0 sin problema · 1 cosmético · 2 menor · 3 importante · 4 crítico.

| Heurística | Hallazgo | Sev. |
| --- | --- | --- |
| 1. Visibilidad del estado | El mensaje temporal tapa contenido: en «Nuevo trabajo» cubre el campo de vencimiento y su error, y en la lista del cliente oculta una tarjeta. Los pagos vencidos se ven igual que los vigentes. | 3 |
| 2. Mundo real | Términos conocidos (acuerdo, pago, saldo), pero en la vista Cliente aparecen los encargos de todos los clientes. | 2 |
| 3. Control y libertad | Rechazar acuerdo o adicional, marcar avance y «Restablecer datos» se ejecutan con un toque, sin confirmación ni deshacer. El «Deshacer» del pago dura 6 s. | 3 |
| 4. Consistencia | La lista del cliente dice «Saldo por cobrar» y su ficha «Saldo por pagar». «Requieren respuesta» significa «esperando al cliente» para el trabajador. | 2 |
| 5. Prevención de errores | Bloquea pagos mayores al saldo, pero acepta vencimientos pasados (01/01/2020) y fechas de pago futuras. | 2 |
| 6. Reconocimiento | El punto «•» de la pestaña Adicionales no se explica. | 1 |
| 7. Flexibilidad | No hay búsqueda; los filtros ayudan solo en parte. | 2 |
| 8. Diseño minimalista | El aviso fijo de simulación ocupa espacio en todas las pantallas. | 1 |
| 9. Recuperación de errores | Errores claros junto al campo, pero el del vencimiento queda tapado por el mensaje temporal. | 1 |
| 10. Ayuda y documentación | No hay orientación de primer uso sobre el cálculo del saldo ni sobre avance y pago. | 2 |

**Resultado:** 10 problemas: 2 importantes, 5 menores y 3 cosméticos.

Evidencia: [`capturas/unidad2/`](capturas/unidad2/) (por ejemplo, `09_cliente_lista_toast_tapa_tarjeta.png`, `10_nuevo_trabajo_toast_tapa_error.png`, `11_propuesta_vencimiento_2020_aceptada.png`).
