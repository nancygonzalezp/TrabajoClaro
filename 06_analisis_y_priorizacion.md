# 6 y 7. Análisis y priorización

> Basado en el ejercicio con perfiles simulados (`03_prueba_usuarios/ejercicio_simulado.md`). Se recalcula con los resultados de las sesiones reales.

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

## Matriz de priorización

Puntaje = severidad × frecuencia.

| Severidad \ Frecuencia | Baja (1 de 5) | Media (2 o 3 de 5) | Alta (4 o 5 de 5) |
| --- | --- | --- | --- |
| **3 · Importante** | — | Falta de confirmación (3/5 · 9) | **Duda sobre adicional pendiente (4/5 · 12)** |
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

Los hallazgos heurísticos y de accesibilidad se corrigieron en la misma iteración (ver `07_rediseno.md`).
