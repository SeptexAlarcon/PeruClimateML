# PeruClimateML — Análisis climático de Lima y Machine Learning

Proyecto personal de **Danilo Alarcon Mitma**, desarrollado en Python para explorar variables meteorológicas de Lima (2020–2025) y experimentar con un modelo inicial de regresión lineal.

> **Estado:** proyecto en desarrollo. Las predicciones son estimaciones exploratorias; este modelo **no** está validado para pronóstico meteorológico futuro. Usa una partición aleatoria de entrenamiento/prueba.

## Funcionalidades

- Extracción de información meteorológica diaria desde la **API NASA POWER**.
- Procesamiento y análisis de temperatura, humedad, precipitación y viento.
- Visualización de series temporales, distribuciones, tendencias y correlaciones.
- Dashboard interactivo hecho con **Streamlit**.
- Modelo de regresión lineal con **scikit-learn**, evaluado mediante MAE, RMSE y R².

## Tecnologías

Python, Pandas, NumPy, Matplotlib, scikit-learn, Streamlit y requests.

## Instalación

Recomendado: Python 3.12.

```bash
python -m venv .venv
```

Activa el entorno:

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:
```bash
source .venv/bin/activate
```

Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecutar el dashboard

Desde la **raíz** del proyecto:

```bash
streamlit run Dashboard/dashboard.py
```

**Nota sobre los datos:** el repositorio no contiene los CSV históricos completos. En la primera ejecución, el dashboard descarga los datos públicos directamente desde NASA POWER y crea automáticamente `data/datos_climaticos.csv` y `data/datos_limpios.csv`. Se necesita conexión a Internet en esa primera ejecución.

También puedes ejecutar el proceso manualmente:

```bash
python src/descargar_datos.py
python src/limpiar_datos.py
python src/analisis.py
```

Los gráficos guardados se crean en `graficos/` al ejecutar el análisis. El dashboard genera los gráficos en memoria sin escribir archivos.

## Estructura del proyecto

```text
Dashboard/
  dashboard.py
  preparar_datos.py
src/
  descargar_datos.py
  limpiar_datos.py
  analisis.py
  funciones.py
  graficos.py
  modelo_prediccion.py
graficos/
requirements.txt
README.md
```

## Datos

Fuente: [NASA POWER](https://power.larc.nasa.gov/). Coordenadas utilizadas: aproximadamente latitud -12.0464, longitud -77.0428. Variables: T2M, T2M_MAX, T2M_MIN, PRECTOTCORR, RH2M y WS10M.

## Limitaciones y mejoras previstas

- Separación aleatoria entre entrenamiento y prueba: no implica validez para pronósticos a futuro.
- Pendiente incorporar validación temporal, comparación con modelos de referencia y pruebas automatizadas.
- La primera descarga depende de la disponibilidad de la API NASA POWER.
- Las funciones de gráficos y resúmenes fueron organizadas para que el repositorio pueda ejecutarse sin el entorno virtual original.

## Autor

Danilo Alarcon Mitma — proyecto personal de análisis de datos y Machine Learning.
