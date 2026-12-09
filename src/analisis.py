import pandas as pd
from funciones import *
from graficos import *
from modelo_prediccion import *
df = pd.read_csv("data/datos_limpios.csv",parse_dates=["DATE"])
df.set_index("DATE", inplace=True)
df["YEAR"] = df.index.year
df["MONTH"] = df.index.month 
df["MONTH_NAME"] = df.index.month_name()
orden_meses = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
    ]
df["MONTH_NAME"] = pd.Categorical(df["MONTH_NAME"],categories=orden_meses,ordered=True)
calculos_principales(df);
analisis_anual(df);
analisis_mensual(df);
analisis_eventos(df);
correlaciones(df);
grafica_temperatura_anual(df);
grafica_temperatura_mensual(df);
grafica_precipitacion_anual(df);
grafico_temperatura_versus_max_min(df);
grafico_histograma_temperatura(df);
grafico_boxplot_temperatura(df);
grafico_scaterplot_temperatura_humedad(df);
grafico_heatmap_correlacion(df);
grafico_serie_temporal_temperatura(df);
grafico_media_movil_temperatura(df);
grafico_tendencia_temperatura(df);
