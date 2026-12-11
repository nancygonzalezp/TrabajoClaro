# 6 y 7. Análisis y priorización

> Basado en los dos ejercicios con perfiles simulados (`03_prueba_usuarios/ejercicio_simulado.md`). No corresponden a personas reales; la matriz es provisional.

## Análisis cualitativo

Tres tipos de dificultad: comprender si un adicional modifica el total, confirmar una decisión económica y distinguir el avance del trabajo de su situación de pago. También aparecen la identificación del saldo y la corrección de un importe inválido.

## Análisis cuantitativo

| Hallazgo | Frecuencia (de 5) | Severidad |
| --- | --- | --- |
| Adicional pendiente | 4 (80 %) | 3 |
| Confirmación de una decisión | 3 (60 %) | 3 |
| Confusión entre avance y pago | 2 (40 %) | 2 |
| Validación de pagos | 2 (40 %) | 2 |
| Confusión entre saldo y total | 1 (20 %) | 2 |

## Ejercicio 3.2 (versión rediseñada)

Desaparecen las dudas sobre si el adicional está sumado y sobre la confirmación. Hallazgos nuevos:

| Hallazgo | Frecuencia (de 3) | Severidad |
| --- | --- | --- |
| Pestaña «Adicionales» no reconocida | 1 (33 %) | 3 |
| Total y saldo confundidos un momento | 1 (33 %) | 1 |
| Cambio de vista sin aviso de que vuelve al Resumen | 1 (33 %) | 1 |
| Duda sobre la etiqueta «Saldo pendiente» | 1 (33 %) | 1 |

## Matriz de priorización

Puntaje = severidad × perfiles afectados (ejercicio 3.1 sobre 5 perfiles; ejercicio 3.2 sobre 3).

| Severidad \ Frecuencia | Baja (1 de 5) | Media (2 o 3 de 5) | Alta (4 o 5 de 5) |
| --- | --- | --- | --- |
| **3 · Importante** | Pestaña Adicionales no reconocida (ej. 3.2: 1/3 · 3) | Falta de confirmación (3/5 · 9) | **Duda sobre adicional pendiente (4/5 · 12)** |
| **2 · Menor** | Confusión entre saldo y total (1/5 · 2) | Entrega y pago; validación de pago (2/5 · 4) | — |
| **1 · Cosmético** | — | — | — |

## Orden de atención

| Orden | Hallazgo | Puntaje |
| --- | --- | --- |
| 1 | Duda sobre adicional pendiente | 12 |
| 2 | Falta de confirmación | 9 |
| 3 | Confusión entre entrega y pago | 4 |
| 4 | Validación de pago poco clara | 4 |
| 5 | Confusión entre saldo y total | 2 |

Los hallazgos del ejercicio 3.1 ya están resueltos en la versión rediseñada. Del ejercicio 3.2 se atiende primero la pestaña Adicionales no reconocida; los tres cosméticos quedan para mantenimiento. Los hallazgos heurísticos y de accesibilidad se corrigieron en la misma iteración (ver `07_rediseno.md`).
