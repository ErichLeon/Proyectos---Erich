# 💪 Lector de señales EMG

> Sistema para adquirir señales electromiográficas (EMG) de los músculos. Combina un circuito analógico que acondiciona la señal con un microcontrolador que la digitaliza.

![Foto del lector EMG](fotos/lector-emg.jpg)
<!-- Sube una foto a la carpeta fotos/ con este nombre, o cambia la ruta. -->

## 🎯 Objetivo
<!-- ¿Para qué sirve? p. ej. medir la activación muscular, controlar un dispositivo, uso académico. -->

## 🧩 Arquitectura del sistema

```
Electrodos → Amplificador de instrumentación → Filtros (pasa-banda / notch 60 Hz)
           → Rectificación / envolvente → ADC del microcontrolador → PC / visualización
```
<!-- Ajusta el diagrama a tu diseño real. -->

## ⚙️ Especificaciones
| Parámetro | Valor |
|---|---|
| Ganancia total | <!-- p. ej. 1000 V/V --> |
| Ancho de banda | <!-- p. ej. 20–500 Hz --> |
| Amplificador de instrumentación | <!-- p. ej. AD620, INA128 --> |
| Microcontrolador | <!-- p. ej. Arduino Uno, ESP32 --> |
| Frecuencia de muestreo | <!-- p. ej. 1 kHz --> |
| Alimentación | <!-- p. ej. baterías ±9 V (por seguridad, aislado de la red) --> |

## 🔌 Hardware
- Esquemáticos y PCB: [`hardware/`](hardware/)
<!-- Explica cada etapa analógica y por qué elegiste esos valores. -->

## 💻 Firmware
- Código: [`firmware/`](firmware/)
<!-- Qué hace el código: lectura del ADC, filtrado digital, envío por serial/Bluetooth. -->

## 📊 Resultados
- Datos de ejemplo: [`datos/`](datos/)
<!-- Gráficas de la señal en reposo y en contracción, capturas del osciloscopio o del Serial Plotter. -->

## ⚠️ Seguridad
<!-- Cómo protegiste al usuario: alimentación por baterías, aislamiento, etc. -->

## 🧠 Lo que aprendí
<!-- Problemas como el ruido de 60 Hz o los artefactos de movimiento, y cómo los resolviste. -->

## 🛠️ Herramientas
<!-- p. ej. KiCad, Arduino IDE, Python/MATLAB para graficar, osciloscopio -->
