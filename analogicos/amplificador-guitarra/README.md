# 🎸 Amplificador de guitarra de dos canales

> Amplificador de guitarra eléctrica de **30 W** con canal **limpio** y canal **distorsionado**, ecualizador de 3 bandas y fuente de alimentación propia. Se diseñó de principio a fin: esquemáticos, PCBs fabricadas en JLCPCB y un chasis con planos mecánicos.

![Amplificador terminado](fotos/amplificador.jpg)
<!-- Sube la mejor foto del amplificador terminado a fotos/ con este nombre. -->

**Tipo:** proyecto universitario en grupo · **Fecha:** abril – julio 2026 · **Estado:** ✅ Terminado y funcionando

---

## 🎯 Objetivo
Diseñar y construir un amplificador de guitarra completo y funcional, con un acabado lo más cercano posible a un producto comercial. Esto incluía la fuente de alimentación, la electrónica de señal, las PCBs y el gabinete.

## 👤 Mi rol: ingeniero de hardware
Me encargué de **todo el diseño electrónico** del amplificador:
- Diseñé **todas las etapas**: la fuente de alimentación, el preamplificador, los dos canales, el ecualizador y la etapa de potencia.
- **Simulé** los circuitos en **Proteus** para validarlos antes de fabricarlos.
- Diseñé las **PCBs** en **EasyEDA** y preparé los archivos para que las fabricara **JLCPCB**.
- Fui el **soporte técnico** del equipo: cuando algo fallaba en el ensamble o en las pruebas, yo diagnosticaba el problema y proponía la solución.

El resto del equipo se encargó de soldar, hacer pruebas y diseñar el chasis.

---

## ⚙️ Especificaciones

| Parámetro | Valor |
|---|---|
| Potencia de salida | 30 W |
| Configuración | Mono |
| Parlante | 4 Ω |
| Alimentación | 18 V (para la etapa de potencia y los op-amps) |
| Canales | 2: limpio y distorsionado |
| Ecualización | 3 bandas: bajos, medios y altos |
| Preamplificador | Op-amps TL072 |
| Distorsión | Recorte duro (*hard clipping*) con diodos |
| Etapa de potencia | TPA3118D2 (Texas Instruments), clase D |
| Simulación | Proteus |
| Diseño de PCB | EasyEDA, fabricación en JLCPCB |

---

## 🧩 Diagrama de bloques

```
                ┌──────────────────────────────────────────────┐
 Red eléctrica →│ Fuente de alimentación (fusibles, filtro EMI, │→ 18 V
                │ filtrado con capacitores)                     │
                └──────────────────────────────────────────────┘

 Guitarra → Preamplificador (TL072) ─┬─ Canal limpio ──────┐
                                     └─ Canal distorsión ──┤
                                                           ▼
                              Ecualizador de 3 bandas (bajos · medios · altos)
                                                           ▼
                              Etapa de potencia clase D (TPA3118D2)
                                                           ▼
                                                 Parlante 4 Ω · 30 W
```

## 🔌 Cómo funciona

### 1. Fuente de alimentación
Fuente de diseño propio. Entrega 18 V a todo el sistema e incluye:
- **Fusibles** que protegen contra sobrecorriente.
- **Filtro EMI** que reduce la interferencia que entra y sale por la red eléctrica.
- **Capacitores de filtrado** que estabilizan la tensión de salida.
<!-- Opcional: ¿es lineal (transformador + puente rectificador) o conmutada? -->

### 2. Preamplificador y canales
La señal de la guitarra, que es muy débil, se amplifica con op-amps **TL072**. Hay dos canales:
- **Limpio:** amplificación fiel, sin distorsión.
- **Distorsionado:** la señal se amplifica con ganancia alta y luego se recorta con **diodos** (*hard clipping*). El recorte aplana los picos de la onda y genera los armónicos que dan el sonido agresivo de rock o metal.

### 3. Ecualizador de 3 bandas
Etapas con op-amps y potenciómetros que ajustan por separado los **bajos, medios y altos**. Funcionan en los dos canales.

### 4. Etapa de potencia
Usé el **TPA3118D2** de Texas Instruments, un amplificador **clase D** de alta eficiencia, con la red de acondicionamiento que recomienda el fabricante (filtro de salida LC y desacoplos). Al ser clase D, disipa poco calor y mueve un parlante de 4 Ω con 30 W a partir de 18 V.

---

## 📐 Diseño y fabricación

| Entregable | Carpeta |
|---|---|
| Esquemáticos de cada etapa | [`esquematicos/`](esquematicos/) |
| Diseño de las PCBs (Gerbers y layout) | [`pcb/`](pcb/) |
| Planos del chasis: explosivo, ensamble y conexiones | [`planos/`](planos/) |
| Fotos del proceso y del resultado | [`fotos/`](fotos/) |
| Pruebas | [`pruebas/`](pruebas/) |

- **Simulación:** Proteus
- **Esquemáticos y PCB:** EasyEDA → fabricación en JLCPCB
- **Chasis:** diseñado por el equipo, con planos explosivo, de ensamble y de conexiones

---

## 📊 Resultados
- Sonido **nítido**, tanto en el canal limpio como en el distorsionado.
- El control de tonos responde bien y permite ajustar las tres bandas en los dos canales.
- Quedó integrado en un gabinete propio, con un acabado de nivel profesional.

🎥 **Video de prueba:** <!-- pega aquí el enlace de YouTube, o arrastra el video al editor de GitHub para incrustarlo -->

---

## 🧠 Desafíos y lo que aprendí

**Ruido al cambiar de canal.** Al cambiar entre el canal limpio y el distorsionado se oía algo de ruido. La causa principal era **interferencia electromagnética de la fuente**, que se acoplaba a las señales pequeñas del preamplificador. Esto me enseñó que, en audio, la fuente y la forma de distribuir la tierra son tan importantes como el circuito de señal.

**Mejoras que haría en una segunda versión:**
- Separar físicamente la fuente del preamplificador y blindar la etapa de señal pequeña.
- Usar una tierra en estrella y separar la tierra de señal de la de potencia.
- Hacer el cambio de canal con *mute* temporal, para eliminar el ruido de la conmutación.
- Añadir más filtrado o regulación en la alimentación de los op-amps.

**Otros aprendizajes:**
- El ciclo completo de un producto electrónico: diseño, PCB, fabricación externa, ensamble mecánico y pruebas.
- Trabajo en equipo y repartición de tareas en un proyecto de ingeniería.
<!-- Agrega lo que tú sientas que aprendiste. -->

---

## 👥 Equipo
<!-- Opcional: nombres de tus compañeros (pídeles permiso) o "Proyecto grupal – [nombre del curso], [universidad]". -->
