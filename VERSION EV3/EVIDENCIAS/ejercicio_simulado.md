# Ejercicio preliminar con perfiles simulados

> Los tiempos, resultados y comentarios de este archivo son **hipotéticos**. El equipo los usó para preparar la observación y practicar el análisis. No corresponden a personas reales. Los resultados de las sesiones reales se registran en `bitacora_sesiones.csv` y en la planilla de métricas.

## Resultados

| Código | Rol | T1 | T2 | T3 | SEQ T2 |
| --- | --- | --- | --- | --- | --- |
| P1 | Trabajador | Logrado / 1:00 | Logrado / 1:50 | Logrado / 1:30 | 6 |
| P2 | Cliente | Logrado / 1:10 | Logrado / 2:20 | Logrado / 1:40 | 5 |
| P3 | Trabajador | No logrado / 1:50 | Logrado / 2:40 | Logrado / 2:00 | 4 |
| P4 | Cliente | Logrado / 1:00 | Logrado / 2:00 | Logrado / 1:45 | 6 |
| P5 | Cliente | Logrado / 1:15 | Logrado / 2:25 | Logrado / 1:55 | 5 |

## Bitácora

| Paso / código | Hallazgo | Comentario hipotético | Severidad |
| --- | --- | --- | --- |
| T1 / P3 | Confusión entre el monto total y el saldo pendiente. | «No sabía cuánto faltaba pagar». | 2 |
| T2 / P1, P2, P3, P5 | Dificultad para identificar si el adicional está incluido en el total. | «¿Los $15.000 ya están sumados?». | 3 |
| T2 / P1, P2, P4 | Necesidad de confirmar la aceptación del adicional. | «Me gustaría revisar antes de aceptar». | 3 |
| T3 / P3, P5 | Dificultad para comprender la validación del monto ingresado. | «No entendí por qué no podía registrar ese pago». | 2 |
| Avance / P3, P5 | Confusión entre el estado de entrega y el estado del pago. | «Pensé que entregado significaba que estaba pagado». | 2 |

## Métricas del ejercicio

- Tasa de éxito: 14 de 15 tareas = 93,3 % (T1 80 %, T2 100 %, T3 100 %).
- Tiempo promedio del recorrido: 1.580 s / 5 = 316 s (5 min 16 s).
- SEQ promedio en T2: (6 + 5 + 4 + 6 + 5) / 5 = 5,2 de 7.
