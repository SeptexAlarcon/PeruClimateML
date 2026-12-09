import numpy as np
import matplotlib.pyplot as plt

# Funciones de visualización reutilizadas por el análisis y Streamlit.
def _guardar(fig, nombre, guardar):
    if guardar:
        fig.savefig("graficos/" + nombre + ".png", dpi=300, bbox_inches="tight")
    return fig

def grafica_temperatura_anual(df, guardar=True):
    serie = df.groupby("YEAR")["T2M"].mean()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(serie.index, serie.values, marker="o")
    ax.set(xlabel="Año", ylabel="Temperatura (°C)", title="Temperatura media anual")
    ax.grid(True)
    return _guardar(fig, "temperatura_promedio_anual", guardar)

def grafica_temperatura_mensual(df, guardar=True):
    serie = df.groupby("MONTH_NAME", observed=False)["T2M"].mean()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(serie.index.astype(str), serie.values)
    ax.tick_params(axis="x", rotation=45)
    ax.set(xlabel="Mes", ylabel="Temperatura (°C)", title="Temperatura media mensual")
    return _guardar(fig, "temperatura_mensual", guardar)

def grafica_precipitacion_anual(df, guardar=True):
    serie = df.groupby("YEAR")["PRECTOTCORR"].sum()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(serie.index.astype(str), serie.values)
    ax.set(xlabel="Año", ylabel="Precipitación (mm)", title="Precipitación total anual")
    return _guardar(fig, "precipitacion_anual", guardar)

def grafico_temperatura_versus_max_min(df, guardar=True):
    serie = df.groupby("MONTH_NAME", observed=False)[["T2M_MAX", "T2M_MIN"]].mean()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(serie.index.astype(str), serie["T2M_MAX"], marker="o", label="Máxima")
    ax.plot(serie.index.astype(str), serie["T2M_MIN"], marker="o", label="Mínima")
    ax.tick_params(axis="x", rotation=45)
    ax.set(ylabel="Temperatura (°C)", title="Temperatura máxima y mínima mensual")
    ax.legend()
    return _guardar(fig, "temperatura_versus", guardar)

def grafico_histograma_temperatura(df, guardar=True):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df["T2M"].dropna(), bins=25)
    ax.set(xlabel="Temperatura (°C)", ylabel="Frecuencia", title="Distribución de temperatura")
    return _guardar(fig, "histograma_temperatura", guardar)

def grafico_boxplot_temperatura(df, guardar=True):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.boxplot(df["T2M"].dropna())
    ax.set(ylabel="Temperatura (°C)", title="Boxplot de temperatura")
    return _guardar(fig, "boxplot_temperatura", guardar)

def grafico_scaterplot_temperatura_humedad(df, guardar=True):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(df["RH2M"], df["T2M"], alpha=.35, s=10)
    ax.set(xlabel="Humedad relativa (%)", ylabel="Temperatura (°C)", title="Temperatura y humedad")
    return _guardar(fig, "scatterplot_temperatura_humedad", guardar)

def grafico_heatmap_correlacion(df, guardar=True):
    cols = ["T2M", "T2M_MAX", "T2M_MIN", "PRECTOTCORR", "RH2M", "WS10M"]
    corr = df[cols].corr()
    fig, ax = plt.subplots(figsize=(9, 6))
    img = ax.imshow(corr, vmin=-1, vmax=1, cmap="coolwarm")
    ax.set_xticks(range(len(cols)), cols, rotation=45, ha="right")
    ax.set_yticks(range(len(cols)), cols)
    fig.colorbar(img, ax=ax)
    return _guardar(fig, "heatmap_correlacion", guardar)

def grafico_serie_temporal_temperatura(df, guardar=True):
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(df.index, df["T2M"])
    ax.set(xlabel="Fecha", ylabel="Temperatura (°C)", title="Serie temporal de temperatura")
    return _guardar(fig, "serie_temporal_temperatura", guardar)

def grafico_media_movil_temperatura(df, guardar=True):
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(df.index, df["T2M"], alpha=.35, label="Temperatura diaria")
    ax.plot(df.index, df["T2M"].rolling(30, min_periods=1).mean(), label="Media móvil (30 días)")
    ax.set(xlabel="Fecha", ylabel="Temperatura (°C)", title="Temperatura y media móvil")
    ax.legend()
    return _guardar(fig, "media_movil_temperatura", guardar)

def grafico_tendencia_temperatura(df, guardar=True):
    x = (df.index - df.index.min()).days.to_numpy()
    y = df["T2M"].to_numpy()
    mask = np.isfinite(y)
    pendiente, intercepto = np.polyfit(x[mask], y[mask], 1)
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(df.index, y, alpha=.35, label="Observada")
    ax.plot(df.index, pendiente * x + intercepto, label="Tendencia lineal")
    ax.set(xlabel="Fecha", ylabel="Temperatura (°C)", title="Tendencia de la temperatura")
    ax.legend()
    return _guardar(fig, "tendencia_temperatura", guardar)

def grafico_real_vs_prediccion(y_test, y_pred, guardar=True):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(y_test, y_pred, alpha=.55)
    lim_inf = min(min(y_test), min(y_pred))
    lim_sup = max(max(y_test), max(y_pred))
    ax.plot([lim_inf, lim_sup], [lim_inf, lim_sup], linestyle="--")
    ax.set(xlabel="Temperatura real (°C)", ylabel="Temperatura estimada (°C)", title="Real vs. estimada")
    return _guardar(fig, "real_vs_predicho", guardar)

def grafico_coeficientes_estandarizados(coeficientes, variables, guardar=True):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(list(variables), list(coeficientes))
    ax.set(xlabel="Coeficiente estandarizado", title="Variables del modelo")
    return _guardar(fig, "coeficientes_estandarizados", guardar)
