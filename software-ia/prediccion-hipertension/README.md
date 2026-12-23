# Predicción de complicaciones en pacientes hipertensos del SIS (Perú)

> A partir de las atenciones de 2022–2023 de un paciente hipertenso del Seguro Integral de Salud (SIS), el modelo estima su riesgo de sufrir en 2024 una complicación grave: ACV/AIT, infarto, insuficiencia cardíaca, enfermedad renal o fallecimiento.

**Resultado principal:** el 10 % de pacientes que el modelo marca con mayor riesgo concentra el **27 % de las complicaciones**, 2.7 veces lo esperado al azar.

![ROC-AUC de cada modelo en test y diferencia frente al Random Forest](results/plots/00_comparacion_roc_auc.png)

## Datos

*Prestaciones de salud asociadas a los asegurados con Hipertensión Arterial*, datos abiertos y anonimizados que publica el SIS en la Plataforma Nacional de Datos Abiertos del Perú.

| Etapa | Tamaño |
|---|---|
| Datos originales | 5 tablas, unos 170 millones de filas y 1.03 millones de pacientes |
| Cohorte final | 419,226 pacientes y 36 variables |
| Pacientes con complicación en 2024 | 5.6 % |
| Conjunto de test | 83,846 pacientes (20 %) |

Este repositorio **no incluye los datos** por su tamaño.

## Cómo funciona

```
5 tablas del SIS → limpieza y cohorte → variables por paciente (2022–2023) → modelos → riesgo en 2024
                                      └→ secuencias mensuales ────────────→ GRU ──┘
```

1. **Preprocesamiento.** Se leen las tablas por bloques con pandas, se limpian con rangos fisiológicos y se resume a cada paciente en una fila.
2. **Modelos.** Se comparan regresión logística, KNN, árbol, Random Forest, gradient boosting, MLP, GRU y ensambles.
3. **Evaluación.** Todos usan los mismos pacientes de test. Como solo el 5.6 % tiene una complicación, se mide con ROC-AUC, PR-AUC, Brier y captura del 10 % de mayor riesgo, no con accuracy.

## Resultados

| Modelo | ROC-AUC | PR-AUC | Brier | Captura del 10 % de mayor riesgo |
|---|---|---|---|---|
| **Ensamble RF + boosting + GRU** | **0.712** | 0.133 | 0.051 | 27.6 % |
| Gradient boosting | 0.709 | 0.133 | 0.051 | 27.1 % |
| MLP | 0.709 | 0.129 | 0.051 | 26.9 % |
| Random Forest | 0.705 | 0.124 | 0.051 | 26.3 % |
| GRU | 0.703 | 0.125 | 0.051 | 26.6 % |
| Regresión logística (baseline) | 0.693 | 0.116 | 0.221 | 24.6 % |

- **Modelo recomendado: gradient boosting.** Casi iguala al ensamble, se entrena en segundos y da probabilidades bien calibradas.
- **La GRU suma al combinarla:** el ensamble supera al Random Forest en 0.007 de ROC-AUC (IC 95 %: 0.005 a 0.009).
- **Lo más reciente pesa más:** el último trimestre de 2023 es el que más influye en la GRU.

![Calibración y curva de decisión](results/plots/17_calibracion_y_beneficio_neto_ensamble.png)

![Importancia de cada trimestre para la GRU](results/plots/08_gru_importancia_por_trimestre.png)

Más detalle: [todas las métricas](results/metrics.csv), [análisis de la comparación](results/model_comparison.txt) y [guía de los gráficos](results/plots/README.md).

## Limitaciones

- La capacidad de discriminación es moderada: sirve para priorizar el seguimiento, no para diagnosticar.
- Solo se ven las complicaciones atendidas en el SIS.
- No hay datos de laboratorio, tabaquismo ni adherencia al tratamiento.
- La presión arterial falta en casi la mitad de las atenciones.

## Estructura

```
notebooks/01_eda.ipynb       análisis exploratorio
notebooks/02_modelos.ipynb   entrenamiento, validación y comparación
src/preprocessing.ipynb      genera el dataset consolidado
src/preprocessing.py         la misma lógica como módulo
src/models.py                modelos con los hiperparámetros elegidos
src/evaluation.py            métricas y gráficos
results/                     métricas, análisis y gráficos
```

## Cómo ejecutarlo

Requiere Python 3.10 o superior y se recomiendan 16 GB de RAM.

```bash
pip install -r requirements.txt
```

1. Crea `data/raw/` y `data/processed/` dentro de esta carpeta.
2. Coloca en `data/raw/` las 5 tablas del SIS descomprimidas y `ubigeo_inei_2025.csv`, de [ubigeos_peru](https://github.com/MichaelSuarez0/ubigeos_peru).
3. Ejecuta `src/preprocessing.ipynb` y luego `notebooks/02_modelos.ipynb`, con las partes en orden.
4. Regenera las métricas y los gráficos:

```bash
python src/evaluation.py
```

**Tecnologías:** Python, pandas, NumPy, scikit-learn, PyTorch, Matplotlib y seaborn.

## Origen

Este proyecto nació como trabajo grupal del curso Inteligencia Artificial Aplicada de la PUCP (2026-2).
