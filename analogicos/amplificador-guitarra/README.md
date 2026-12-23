# 🎸 Amplificador de guitarra de dos canales

> Amplificador de guitarra eléctrica de **30 W** con canal **limpio** y canal **distorsionado**, ecualizador de 3 bandas y fuente de alimentación propia. Se diseñó de principio a fin: esquemáticos, PCBs fabricadas en JLCPCB y un chasis con planos mecánicos.

![PCB del preamplificador: entrada, distorsión y ecualizador de cada canal](pcb/preamplificador.png)

**Tipo:** proyecto grupal del curso Fabricación de Equipos Electrónicos (PUCP) · **Fecha:** abril – julio 2026 · **Estado:** ✅ Terminado y funcionando

---

## 🎯 Objetivo
Diseñar y construir un amplificador de guitarra completo y funcional, con un acabado lo más cercano posible a un producto comercial. Esto incluía la fuente de alimentación, la electrónica de señal, las PCBs y el gabinete.

## 👤 Mi rol: ingeniero de hardware
Me encargué de **todo el diseño electrónico** del amplificador:
- Diseñé **todas las etapas**: la fuente de alimentación con su protección, el preamplificador, los dos canales con sus ecualizadores, el distorsionador, el sumador y la etapa de potencia.
- **Simulé** los circuitos en **Proteus** para validarlos antes de fabricarlos.
- Diseñé las **4 PCBs** en **EasyEDA** y preparé los archivos para que las fabricara **JLCPCB**.
- Fui el **soporte técnico** del equipo: cuando algo fallaba en el ensamble o en las pruebas, yo diagnosticaba el problema y proponía la solución.

El resto del equipo se encargó de soldar, hacer pruebas y diseñar el chasis.

---

## ⚙️ Especificaciones

| Parámetro | Valor |
|---|---|
| Potencia de salida | 30 W |
| Configuración | Mono |
| Parlante | 4 Ω |
| Alimentación | Fuente lineal propia con 2 transformadores: **±12 V** regulados (op-amps) y **+21 V** (etapa de potencia) |
| Entrada | Jack de 6.35 mm |
| Canales | 2, limpio y distorsionado, cada uno con su control de nivel |
| Ecualización | 3 bandas (bajos, medios y altos), **independiente en cada canal** |
| Preamplificador | Op-amps TL072 y LF347 |
| Distorsión | Recorte duro (*hard clipping*) con diodos 1N4148, con controles de distorsión y presencia |
| Mezcla de canales | Sumador con op-amp |
| Etapa de potencia | TPA3118D2 (Texas Instruments), clase D, alimentado a 21 V |
| Arquitectura | Modular: 4 PCBs (fuente, preamplificador, sumador y potencia) |
| Simulación | Proteus |
| Diseño de PCB | EasyEDA, fabricación en JLCPCB |

---

## 🧩 Diagrama de bloques

```
                ┌───────────────────────────────────────────────┐
 Red 220 V AC →│ PCB 1 · Fuente y protección                    │→ ±12 V (op-amps)
                │ NTC, varistor, filtro EMI, 2 transformadores    │→ +21 V (potencia)
                └───────────────────────────────────────────────┘

            ┌─ PCB 2 · Preamplificador ─────────────────────────────────┐
 Guitarra ──┤  Canal limpio      → Ecualizador 3 bandas → Nivel ─────────┤
 (jack 6.35)│  Canal distorsión  → Ecualizador 3 bandas → Distorsionador │
            │                      (diodos, distorsión, presencia)       │
            └───────────────────────────────────────────────────────────┘
                                         ▼
                          PCB 3 · Sumador (mezcla los dos canales)
                                         ▼
                          PCB 4 · Potencia clase D (TPA3118D2, 21 V)
                                         ▼
                                Parlante 4 Ω · 30 W
```

## 🔌 Cómo funciona

### 1. Fuente de alimentación y protección
Fuente **lineal** de diseño propio, alimentada desde la red de 220 V AC, con dos secciones:
- **Protección de entrada:** termistores **NTC** que limitan la corriente de arranque al encender, un **varistor** contra sobretensiones y un capacitor de **filtro EMI**. Se complementa con fusibles.
- **±12 V para los op-amps:** transformador, puente de diodos 1N4007, filtrado con 3 × 1000 µF por rama y reguladores lineales **LM7812 / LM7912**.
- **+21 V para la etapa de potencia:** un segundo transformador, puente rectificador **KBPC610** y un banco de **5 × 4700 µF** que soporta los picos de corriente de los graves.

Usar transformadores separados reduce el efecto de los picos de corriente de la etapa de potencia sobre la etapa de señal pequeña.

![Esquemático de la fuente](esquematicos/fuente.png)

### 2. Preamplificador y canales
La señal de la guitarra entra por un jack de 6.35 mm y se divide en dos canales, cada uno con su propio **ecualizador de 3 bandas** (bajos, medios y altos) hecho con op-amps y potenciómetros:
- **Limpio:** amplificación fiel, sin distorsión, con control de nivel.
- **Distorsionado:** después de su ecualizador, la señal pasa por un **distorsionador**. Una etapa con TL072 de ganancia alta (control de **distorsión** de 500 kΩ) la lleva a unos diodos **1N4148** en antiparalelo que recortan los picos (*hard clipping*). Ese recorte genera los armónicos del sonido de rock o metal. Al final, un control de **presencia** ajusta el brillo.

![Esquemático del preamplificador](esquematicos/preamplificador.png)

### 3. Sumador
Una PCB dedicada mezcla los dos canales con un **sumador con op-amp** (red de resistencias de 10 kΩ) y envía una sola señal a la etapa de potencia.

### 4. Etapa de potencia
Usé el **TPA3118D2** de Texas Instruments, un amplificador **clase D** de alta eficiencia, alimentado a **21 V**. Lo implementé con la red que recomienda el fabricante: ganancia configurada con un divisor resistivo, desacoplos en la alimentación, capacitores de *bootstrap* y un **filtro LC de salida** (10 µH / 680 nF) con *snubbers* RC. Al ser clase D, disipa poco calor y mueve un parlante de 4 Ω con 30 W.

![Esquemático de la etapa de potencia](esquematicos/potencia.png)

![PCB de la etapa de potencia](pcb/potencia.png)

---

## 📐 Diseño y fabricación

| Etapa | Esquemático | PCB y lista de materiales | Simulación en Proteus |
|---|---|---|---|
| Fuente y protección | [PDF](esquematicos/fuente.pdf) | — | [Proyecto](simulaciones/fuente.pdsprj) |
| Preamplificador | [PDF](esquematicos/preamplificador.pdf) | [PDF](pcb/preamplificador.pdf) | [Canal limpio](simulaciones/preamplificador-limpio.pdsprj) · [Distorsionador](simulaciones/distorsionador.pdsprj) |
| Sumador | — | — | [Proyecto](simulaciones/sumador.pdsprj) |
| Potencia (TPA3118D2) | [PDF](esquematicos/potencia.pdf) | [PDF](pcb/potencia.pdf) | — |

- **Simulación:** Proteus
- **Esquemáticos y PCB:** EasyEDA → fabricación en JLCPCB
- **Chasis:** diseñado por el equipo, con planos explosivo, de ensamble y de conexiones

---

## 📊 Resultados
- Sonido **nítido**, tanto en el canal limpio como en el distorsionado.
- El control de tonos responde bien y permite ajustar las tres bandas en los dos canales.
- Quedó integrado en un gabinete propio, con un acabado de nivel profesional.

---

## 🧠 Desafíos y lo que aprendí

**Ruido al cambiar de canal.** Al cambiar entre el canal limpio y el distorsionado se oía algo de ruido. La causa principal era **interferencia electromagnética de la fuente**, que se acoplaba a las señales pequeñas del preamplificador. Esto me enseñó que, en audio, la fuente y la forma de distribuir la tierra son tan importantes como el circuito de señal.

**Mejoras que haría en una segunda versión:**
- Separar físicamente la fuente del preamplificador y blindar la etapa de señal pequeña.
- Usar una tierra en estrella y separar la tierra de señal de la de potencia.
- Hacer el cambio de canal con *mute* temporal, para eliminar el ruido de la conmutación.
- Revisar la distribución del cableado entre las 4 PCBs y alejar la etapa clase D, que conmuta a alta frecuencia, de las entradas de señal.

**Otros aprendizajes:**
- El ciclo completo de un producto electrónico: diseño, PCB, fabricación externa, ensamble mecánico y pruebas.
- Trabajo en equipo y repartición de tareas en un proyecto de ingeniería.
