# 8. Propuesta de rediseño e iteración

Versión rediseñada: `../index.html`. Versión anterior: `../versiones/unidad2/index.html`.

| Hallazgo priorizado | Cambio implementado | Justificación |
| --- | --- | --- |
| Adicional pendiente | Se indica que solo suma al aceptarse y se muestran los dos saldos posibles. | Permite anticipar el costo de la decisión. |
| Falta de confirmación | Diálogo con el monto y el efecto de aceptar o rechazar, con botón Cancelar. | Reduce el riesgo de aceptar por error. |
| Entrega y pago | Saldo y avance separados; la pestaña Avance explica que son independientes. | Evita interpretar la entrega como pago completo. |
| Validación de pago | El formulario muestra el saldo actual, limita el importe y explica el error. | Facilita corregir un monto inválido. |
| Saldo y total | Ficha con saldo destacado, total acordado y monto pagado. | Evita calcular los montos mentalmente. |
| Fechas vencidas y fechas imposibles (heurísticas 1 y 5) | Etiqueta «Pago vencido»; se rechazan vencimientos anteriores a hoy y pagos con fecha futura. | La versión anterior aceptó un vencimiento al 01/01/2020 y mostraba los vencidos como vigentes. |
| Filtro ambiguo (heurística 4) | «Esperando al cliente» en la vista trabajador y «Por responder» en la del cliente. | El trabajador veía «Requieren respuesta» sin nada que responder. |
| Diálogo y «Deshacer» (accesibilidad) | Escape cierra, Tab no sale del diálogo, el foco vuelve al botón de origen; «Deshacer» sin límite de tiempo; en el teléfono el mensaje aparece arriba. | Prueba con teclado. |
| Pestaña Adicionales no reconocida (ejercicio 3.2) | En la vista cliente, si hay un adicional pendiente, aviso con el botón «Revisar adicional» que abre esa pestaña y le da el foco. | S2 buscó el cobro extra en la pestaña Acuerdo (simulación). |
| Contraste y estructura (accesibilidad) | Colores #5b6b77, #14756b y foco #b45309; etiqueta oculta, encabezados en orden y campos etiquetados. | Contrastes de 2,13 a 4,50:1 y cinco tipos de error de axe-core. |

## Comprobación

- Seis pruebas de lógica correctas: saldo inicial $60.000, aceptación $75.000, rechazo $60.000, abono de $10.000 y su reversión, avance independiente del pago y validación del importe.
- axe-core sin infracciones en seis pantallas tras las correcciones de accesibilidad.
- Validaciones nuevas probadas: vencimiento 01/01/2020 → «La fecha de pago no puede ser anterior a hoy»; pago con fecha 2030 → «La fecha del pago no puede ser posterior a hoy».
- Aviso «Revisar adicional»: abre la pestaña Adicionales, le da el foco y no genera infracciones en axe-core.
- Pendiente: comprobar el efecto en personas reales en la próxima iteración.

Capturas: [`capturas/rediseno/`](capturas/rediseno/).
