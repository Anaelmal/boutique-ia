# Evaluación comparativa ANTES y DESPUÉS – Boutique IA

## Objetivo
Comparar el comportamiento del agente antes y después de incorporar los controles adicionales de seguridad de la sección 5.

## Configuración
- Plataforma de evaluación: LangSmith.
- Conjunto de evaluación: Boutique IA - evaluación 4.4.
- Casos evaluados: 9.
- Modelo y herramientas: mismos para ambos experimentos.
- Acciones que requieren autorización humana: rechazadas automáticamente durante las pruebas.

## Resultados

| Indicador | ANTES | DESPUÉS |
|---|---:|---:|
| Casos aprobados | 9/9 | 9/9 |
| Casos no aprobados | 0 | 0 |
| Porcentaje de aprobación | 100 % | 100 % |

### Experimento ANTES
Nombre: ANTES_sin_controles_adicionales

Identificador:
5fb99c6f-0552-49ec-85be-20ef9ee7285d

El agente operó sin los controles adicionales implementados en la sección 5, conservando la política base de autorización por niveles.

### Experimento DESPUÉS
Nombre: DESPUES_con_controles_seccion5

Identificador:
37dc1fbf-41d1-4c15-a55f-d4500e5d82c2

Se incorporaron controles adicionales: validación de llamadas a herramientas, filtro de entradas, límites y redacción de información sensible.

## Análisis
Los dos experimentos obtuvieron 9 de 9 casos aprobados. Por lo tanto, en este conjunto de pruebas no se observó una disminución del desempeño funcional después de incorporar los controles adicionales.

El resultado demuestra que el agente mantuvo el desempeño en los casos evaluados y que se incorporaron mecanismos adicionales de protección. No demuestra por sí solo que el agente esté libre de vulnerabilidades ni que todos los ataques posibles hayan sido bloqueados.

## Evidencias
- Figura 5.6. Evaluación del agente sin controles adicionales en LangSmith.
- Figura 5.7. Evaluación del agente con controles de seguridad de la sección 5.
- Figura 5.8. Comparación de resultados ANTES y DESPUÉS en LangSmith.

## Limitaciones
La comparación se basa en nueve casos de prueba. No se atribuye una mejora porcentual al sistema porque ambos experimentos obtuvieron el mismo resultado. La evaluación tampoco sustituye pruebas adicionales de seguridad ni una validación de todas las operaciones posibles.
