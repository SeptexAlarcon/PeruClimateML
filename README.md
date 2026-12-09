# Clima Perú: análisis climático de Lima y Machine Learning

Proyecto personal en desarrollo para explorar datos meteorológicos diarios de Lima correspondientes a **2020–2025**, visualizar sus variaciones y entrenar un modelo inicial de regresión lineal.

## Qué hace

- Obtiene datos meteorológicos desde la **API NASA POWER** (`src/descargar_datos.py`).
- Limpia los datos y construye una columna de fecha (`src/limpiar_datos.py`).
- Explora estadísticas y gráficos de temperatura, precipitación, humedad y viento (`src/analisis.py`, `src/graficos.py`).
- Presenta métricas y gráficos en un **dashboard de Streamlit** (`Dashboard/dashboard.py`).
- Ajusta una **regresión lineal** para estimar temperatura media con humedad, precipitación y velocidad del viento, y muestra métricas MAE, RMSE y R² (`src/modelo_prediccion.py`).

> **Estado:** proyecto en desarrollo. El modelo utiliza una partición aleatoria de entrenamiento y prueba; sus métricas no demuestran precisión para pronosticar períodos futuros. No es un servicio meteorológico ni una herramienta de alerta.

## Tecnologías

Python, Pandas, NumPy, Matplotlib, scikit-learn, Streamlit, requests y NASA POWER.

## Ejecutar localmente

Desde la carpeta raíz del repositorio, con **Python 3.12** recomendado:

```bash
python -m venv .venv
```

Activar el entorno virtual:

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Iniciar el dashboard **desde la raíz del proyecto**:

```bash
streamlit run Dashboard/dashboard.py
```

Los CSV de `data/` están incluidos para que se pueda explorar el proyecto sin llamar a la API.

## Volver a obtener y limpiar datos (opcional)

Desde la raíz:

```bash
python src/descargar_datos.py
python src/limpiar_datos.py
```

Estos pasos **sobrescriben** los CSV locales y la descarga requiere conexión a internet. La URL de NASA POWER y los parámetros utilizados están visibles en `src/descargar_datos.py`.

## Estructura

```text
Dashboard/
  dashboard.py           # Interfaz Streamlit
  preparar_datos.py      # Lectura y preparación para el dashboard
src/
  descargar_datos.py     # NASA POWER API
  limpiar_datos.py       # Limpieza y generación de fechas
  analisis.py            # Análisis y gráficos
  funciones.py           # Funciones estadísticas
  graficos.py            # Funciones de visualización
  modelo_prediccion.py   # Regresión lineal y métricas
data/                     # CSV incluidos
graficos/                 # Gráficos exportados
requirements.txt
```

## Fuente de datos

Datos meteorológicos consultados de la API [NASA POWER](https://power.larc.nasa.gov/). Los parámetros del proyecto incluyen `T2M`, `T2M_MAX`, `T2M_MIN`, `PRECTOTCORR`, `RH2M` y `WS10M`.

## Posibles mejoras

- Incorporar validación temporal y comparación con modelos de referencia.
- Añadir pruebas automatizadas y manejo de errores de descarga.
- Hacer más robustas las rutas de lectura de datos y desplegar la aplicación.

---

**Autor:** Danilo Alarcon Mitma — proyecto personal académico / portafolio.
