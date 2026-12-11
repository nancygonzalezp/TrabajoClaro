# Ejercicios con perfiles simulados

> Los tiempos, resultados y comentarios de este archivo son **hipotéticos**. No corresponden a personas reales y no reemplazan una prueba con usuarios. No se realizaron sesiones con personas reales; esa prueba queda como primer paso de la próxima iteración, con el guion, el consentimiento, la hoja SEQ y la planilla de esta carpeta.

## Ejercicio 3.1 (antes del rediseño)

### Resultados

| Código | Rol | T1 | T2 | T3 | SEQ T2 |
| --- | --- | --- | --- | --- | --- |
| P1 | Trabajador | Logrado / 1:00 | Logrado / 1:50 | Logrado / 1:30 | 6 |
| P2 | Cliente | Logrado / 1:10 | Logrado / 2:20 | Logrado / 1:40 | 5 |
| P3 | Trabajador | No logrado / 1:50 | Logrado / 2:40 | Logrado / 2:00 | 4 |
| P4 | Cliente | Logrado / 1:00 | Logrado / 2:00 | Logrado / 1:45 | 6 |
| P5 | Cliente | Logrado / 1:15 | Logrado / 2:25 | Logrado / 1:55 | 5 |

### Bitácora

| Paso / código | Hallazgo | Comentario hipotético | Severidad |
| --- | --- | --- | --- |
| T1 / P3 | Confusión entre el monto total y el saldo pendiente. | «No sabía cuánto faltaba pagar». | 2 |
| T2 / P1, P2, P3, P5 | Dificultad para identificar si el adicional está incluido en el total. | «¿Los $15.000 ya están sumados?». | 3 |
| T2 / P1, P2, P4 | Necesidad de confirmar la aceptación del adicional. | «Me gustaría revisar antes de aceptar». | 3 |
| T3 / P3, P5 | Dificultad para comprender la validación del monto ingresado. | «No entendí por qué no podía registrar ese pago». | 2 |
| Avance / P3, P5 | Confusión entre el estado de entrega y el estado del pago. | «Pensé que entregado significaba que estaba pagado». | 2 |

### Métricas

- Tasa de éxito: 14 de 15 tareas = 93,3 % (T1 80 %, T2 100 %, T3 100 %).
- Tiempo promedio del recorrido: 1.580 s / 5 = 316 s (5 min 16 s).
- SEQ promedio en T2: (6 + 5 + 4 + 6 + 5) / 5 = 5,2 de 7.

## Ejercicio 3.2 (versión rediseñada)

Tres perfiles simulados (S1 a S3), mismas tareas T1 a T3.

### Resultados

| Código | Perfil simulado | T1 | T2 | T3 | SEQ T2 |
| --- | --- | --- | --- | --- | --- |
| S1 | Trabajador, electricista independiente | Logrado / 0:50 | Logrado / 1:35 | Logrado / 1:10 | 6 |
| S2 | Clienta de unos 60 años, poca experiencia con apps | Logrado / 1:25 | No logrado / 3:00 | Logrado / 1:45 | 3 |
| S3 | Clienta de unos 30 años, usa muchas apps | Logrado / 0:40 | Logrado / 1:10 | Logrado / 1:15 | 6 |

### Bitácora

| Paso / código | Hallazgo | Comentario hipotético | Severidad |
| --- | --- | --- | --- |
| T2 / S2 | No reconoce la pestaña «Adicionales» como el lugar del cobro extra y lo busca en «Acuerdo». | «¿Dónde está lo que me cobró de más?» | 3 |
| T1 / S2 | Confunde primero el total con el saldo y se corrige sola. | «Ah, no, lo que debo es lo de arriba». | 1 |
| T3 / S1 | No nota que al cambiar de vista la aplicación vuelve al Resumen. | «¿Dónde quedó el trabajo que estaba viendo?» | 1 |
| Cierre / S3 | Duda si «Saldo pendiente» en la lista significa que ella debe ese monto. | «Saldo pendiente, ¿es lo que me falta pagar?» | 1 |

### Métricas

- Tasa de éxito: 8 de 9 = 88,9 % (T2: 2 de 3 = 66,7 %).
- Tiempo promedio por recorrido: (215 + 370 + 185) / 3 = 256,7 s (4 min 17 s).
- SEQ promedio en T2: (6 + 3 + 6) / 3 = 5,0.

Cálculo en `../04_metricas/planilla_metricas.xlsx`.

### Ajuste derivado

El hallazgo de S2 llevó a agregar, en la vista cliente, un aviso con el botón «Revisar adicional» cuando hay un adicional pendiente. Capturas: `../capturas/rediseno/movil_10_simulacion_S2_sin_aviso.png` y `movil_11_aviso_revisar_adicional.png`.
