# Dispensador automático de alimento para mascotas

> Sistema que pesa el plato con una celda de carga y abre o cierra la compuerta del alimento según el peso.

![Prototipo del dispensador durante las pruebas en el laboratorio](fotos/prototipo.jpg)

**Contexto:** proyecto en pareja para el curso Diseño Electrónico 1

**Mi aporte:** hice el diseño del circuito, los cálculos, la simulación, el programa del Arduino, el armado del prototipo y las pruebas.

## Objetivo

Mantener comida en el plato sin usar horarios fijos. El sistema mide el peso: abre la compuerta cuando queda poco alimento y la cierra cuando el plato se llena.

## Cómo funciona

```
Celda de carga → AD620 → Disparador Schmitt (LM358) → Arduino UNO → Servomotor
   (1 kg)          └───→ Comparador (LM339) → LED de estado
```

| Etapa | Diseño |
|---|---|
| Sensor | Celda de carga de 1 kg y 1 mV/V. Con 5 V entrega 5 µV por gramo |
| Amplificación | AD620 con RG = 49.9 Ω, ganancia teórica de 991 |
| Decisión | LM358 como disparador Schmitt, con umbrales de 1.25 V y 2.00 V |
| Aviso | LM339 con referencia de 1.25 V y dos LED: uno indica que falta alimento y el otro, que hay suficiente |
| Control | Arduino UNO lee la salida del Schmitt y mueve el servomotor |

## Umbrales de peso

Los pesos incluyen unos 200 g del plato y su soporte.

| Peso total | Señal de la celda | Salida del AD620 | Acción |
|---|---|---|---|
| Baja de 250 g | 1.25 mV | 1.25 V | Abre la compuerta |
| Sube de 400 g | 2.00 mV | 2.00 V | Cierra la compuerta |

Entre los dos umbrales el sistema mantiene su último estado. Esa histéresis de 0.75 V (150 g) evita que el servomotor se active por vibraciones o ruido.

### Cálculo del disparador Schmitt

El umbral depende de R2 = 150 kΩ (a 5 V), R3 = 70 kΩ (a tierra), R4 = 175 kΩ (realimentación) y la salida Vo del LM358:

```
V = (5/R2 + Vo/R4) / (1/R2 + 1/R3 + 1/R4)

Vo = 0 V    →  1.25 V
Vo = 3.5 V  →  2.00 V
```

Con una fuente de 5 V, la salida alta del LM358 no llega a 5 V. En la simulación queda en unos 3.5 V.

## Simulación

![Simulación del circuito en Proteus](hardware/esquematico.png)

En la simulación, dos fuentes de tensión reemplazan a la celda de carga. Solo aparece el LED que indica que falta alimento; el segundo se agregó en el prototipo.

## Resultados

El prototipo funcionó: la compuerta se abría cuando el peso bajaba del umbral mínimo y se cerraba cuando el plato se llenaba.

![Circuito en protoboard con el Arduino UNO](fotos/circuito.jpg)

| Medida | Esperado | Obtenido |
|---|---|---|
| Ganancia del AD620 (simulación) | 991 | 989.8 |
| Salida alta del Schmitt (prototipo) | 3.5 V | 3.4 V |
| Salida baja del Schmitt (prototipo) | 0 V | 0.6 V |

El Arduino reconoce ambos niveles. Con esos voltajes medidos, los umbrales calculados pasan a unos 1.38 V y 1.98 V, es decir, 276 g y 396 g.

## Limitaciones y mejoras

- **Rango del AD620:** con una fuente única de 5 V, su salida no llega a 0 V ni a 5 V. El umbral de 1.25 V queda cerca del límite inferior. Subir la tensión de referencia del AD620 daría más margen.
- **Ruido:** agregar un filtro pasa-bajos en la entrada del AD620.
- **Servomotor:** separar su alimentación de la del circuito analógico para reducir la interferencia.

## Herramientas

Proteus para la simulación. Protoboard, Arduino UNO, multímetro y equipos de laboratorio para el prototipo.
