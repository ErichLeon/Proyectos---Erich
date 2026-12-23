# Lector de señales EMG

> Circuito que acondiciona la señal eléctrica de los músculos (electromiografía, EMG) para que el ADC de un microcontrolador pueda leerla.

![Respuesta en frecuencia calculada de los filtros](calculos/respuesta_filtros.png)

**Fecha:** octubre – noviembre 2026

## Objetivo

La señal EMG de superficie es pequeña y se mezcla con ruido: movimiento de los electrodos a baja frecuencia e interferencia a alta frecuencia. El circuito la amplifica, conserva la banda útil y la lleva al rango de un ADC.

## Cadena de señal

```
Electrodos → Amplificador de → Pasa-altos → Pasa-bajos → Desplazamiento → Protección → ADC
(jack)       instrumentación   4.º orden    4.º orden    de nivel         y filtro RC
```

| Etapa | Diseño |
|---|---|
| Entrada | Jack para electrodos y amplificador de instrumentación en zócalo DIP-8 |
| Ganancia | Dos resistencias de 1.3 kΩ en paralelo (650 Ω), unas 77 veces con un AD620 o equivalente |
| Pasa-altos | Sallen-Key de 4.º orden con TL072 |
| Pasa-bajos | Sallen-Key de 4.º orden con TL072 |
| Banda de paso calculada | 16 a 542 Hz a −3 dB |
| Salida al ADC | Desplazamiento de nivel, diodos Schottky BAT85 y filtro RC de 2.2 kΩ y 100 nF |

## Esquemático

[![Esquemático del lector EMG](hardware/esquematico.png)](hardware/esquematico.pdf)

**Correcciones pendientes en esta versión del plano:**

- Intercambiar los pines 4 y 8 de los TL072: el 4 es la alimentación negativa y el 8, la positiva.
- Intercambiar las entradas de U2.1, para que R3 realimente la entrada inversora.
- Usar un regulador de 3.3 V en U6. El plano indica un AMS1117-5.0, que entrega 5 V.
- Definir de dónde salen los ±9 V.

## Filtros

Cada filtro une dos etapas Sallen-Key de 2.º orden con ganancia unitaria. Los factores de calidad, cercanos a 0.54 y 1.31, dan una respuesta tipo Butterworth, plana en la banda de paso.

| Filtro | Etapa 1 | Etapa 2 |
|---|---|---|
| Pasa-altos | 41.7 kΩ, 48.7 kΩ y 2 × 220 nF | 17.4 kΩ, 118 kΩ y 2 × 220 nF |
| Pasa-bajos | 2 × 3.3 kΩ, 100 nF y 82 nF | 2 × 7.5 kΩ, 100 nF y 15 nF |

La gráfica usa valores nominales y op-amps ideales. No es una medición. Se genera con [`respuesta_filtros.py`](calculos/respuesta_filtros.py).

## Pruebas con un filtro notch de 60 Hz

La interferencia de la red eléctrica (60 Hz) cae dentro de la banda útil, así que el pasa-altos y el pasa-bajos no la eliminan. Por eso simulamos en Proteus varios filtros notch con distintos valores. Ninguno dio el resultado esperado:

- **Poca atenuación:** no reducían lo suficiente la señal de 60 Hz.
- **Distorsión en la banda:** la ganancia subía en otras frecuencias y deformaba la señal EMG.

El diseño quedó sin notch, para no alterar la señal útil.

**Qué probaría en una segunda versión:** un notch digital después del ADC, que no depende de la tolerancia de los componentes, y reducir la interferencia desde la entrada con cables blindados y un circuito de pierna derecha (*driven right leg*).

## Herramientas

EasyEDA para el esquemático y la PCB. Proteus para las simulaciones. Python, NumPy y Matplotlib para el cálculo de los filtros.
