import streamlit as st
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from modelo_prediccion import entrenar_modelo

from graficos import (
    grafica_temperatura_anual,
    grafica_temperatura_mensual,
    grafica_precipitacion_anual,
    grafico_temperatura_versus_max_min,
    grafico_histograma_temperatura,
    grafico_boxplot_temperatura,
    grafico_scaterplot_temperatura_humedad,
    grafico_heatmap_correlacion,
    grafico_serie_temporal_temperatura,
    grafico_media_movil_temperatura,
    grafico_tendencia_temperatura,
    grafico_real_vs_prediccion,
    grafico_coeficientes_estandarizados
)

from preparar_datos import cargar_datos_dashboard


st.set_page_config(
    page_title="Dashboard Climático de Lima",
    page_icon="🌤️",
    layout="wide"
)


st.title("🌤️ Dashboard Climático de Lima")
st.write("Datos climáticos de Lima entre 2020 y 2025")

df = cargar_datos_dashboard()

anho = sorted(df["YEAR"].unique())

anho_seleccionado = st.selectbox(
    "Selecciona el año",
    anho
)

df_filtrado = df[
    df["YEAR"] == anho_seleccionado
]


# MÉTRICAS
temp_promedio = df_filtrado["T2M"].mean()
humedad_promedio = df_filtrado["RH2M"].mean()
precipitacion_total = df_filtrado["PRECTOTCORR"].sum()
viento_promedio = df_filtrado["WS10M"].mean()


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🌡️ Temperatura Promedio",
    f"{temp_promedio:.2f} °C"
)

col2.metric(
    "💧 Humedad Promedio",
    f"{humedad_promedio:.2f} %"
)

col3.metric(
    "🌧️ Precipitación Total",
    f"{precipitacion_total:.2f} mm"
)

col4.metric(
    "💨 Velocidad del Viento",
    f"{viento_promedio:.2f} m/s"
)

st.header(
    f"📊 Análisis climático de {anho_seleccionado}"
)

st.subheader("Temperatura diaria")

fig = grafico_serie_temporal_temperatura(
    df_filtrado,
    guardar=False
)

st.pyplot(fig)

st.subheader("Temperatura promedio mensual")

fig = grafica_temperatura_mensual(
    df_filtrado,
    guardar=False
)

st.pyplot(fig)

st.subheader("Temperatura máxima y mínima promedio por mes")

fig = grafico_temperatura_versus_max_min(
    df_filtrado,
    guardar=False
)

st.pyplot(fig)

st.subheader("Temperatura diaria y media móvil")

fig = grafico_media_movil_temperatura(
    df_filtrado,
    guardar=False
)

st.pyplot(fig)


# HISTOGRAMA + BOXPLOT
st.subheader("Distribución de temperaturas")

col1, col2 = st.columns(2)

with col1:

    fig = grafico_histograma_temperatura(
        df_filtrado,
        guardar=False
    )

    st.pyplot(fig)


with col2:

    fig = grafico_boxplot_temperatura(
        df_filtrado,
        guardar=False
    )

    st.pyplot(fig)

st.subheader("Temperatura vs humedad")

fig = grafico_scaterplot_temperatura_humedad(
    df_filtrado,
    guardar=False
)

st.pyplot(fig)

st.header("📈 Análisis histórico 2020 - 2025")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Temperatura promedio anual")

    fig = grafica_temperatura_anual(
        df,
        guardar=False
    )

    st.pyplot(fig)


with col2:

    st.subheader("Precipitación total anual")

    fig = grafica_precipitacion_anual(
        df,
        guardar=False
    )

    st.pyplot(fig)

st.subheader("Correlación entre variables")

fig = grafico_heatmap_correlacion(
    df,
    guardar=False
)

st.pyplot(fig)

st.subheader("Tendencia de la temperatura")

fig = grafico_tendencia_temperatura(
    df,
    guardar=False
)

st.pyplot(fig)

# ==================================================
# MACHINE LEARNING
# ==================================================

st.header("🤖 Modelo de Machine Learning")

st.write(
    "Modelo de regresión lineal para predecir la temperatura "
    "a partir de la humedad, precipitación y velocidad del viento."
)

resultados = entrenar_modelo(df)


# MÉTRICAS DEL MODELO

col1, col2, col3 = st.columns(3)

col1.metric(
    "MAE",
    f"{resultados['mae']:.2f} °C"
)

col2.metric(
    "RMSE",
    f"{resultados['rmse']:.2f} °C"
)

col3.metric(
    "R²",
    f"{resultados['r2']:.2f}"
)


# GRÁFICO REAL VS PREDICHO

st.subheader("Temperatura real vs temperatura predicha")

fig = grafico_real_vs_prediccion(
    resultados["y_test"],
    resultados["y_pred"],
    guardar=False
)

st.pyplot(fig)


# COEFICIENTES ESTANDARIZADOS

st.subheader("Influencia relativa de las variables")

fig = grafico_coeficientes_estandarizados(
    resultados["coeficientes_estandarizados"],
    resultados["variables"],
    guardar=False
)

st.pyplot(fig)

st.header(
    f"📋 Datos del año {anho_seleccionado}"
)

st.dataframe(
    df_filtrado,
    width="stretch"
)
