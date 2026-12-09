def calculos_principales(df):
    print("REPORTE CLIMÁTICO DE LIMA (2020–2025)")
    print("Total de registros:", len(df))
    print("Fecha inicial:", df.index.min())
    print("Fecha final:", df.index.max())
    print("Valores faltantes por columna:\n", df.isnull().sum())
    print("Registros duplicados:", df.duplicated().sum())
    print("Estadísticas descriptivas:\n", df.describe())
    for campo, nombre, funcion in [
        ("T2M_MAX", "Temperatura máxima (°C)", "max"),
        ("T2M_MIN", "Temperatura mínima (°C)", "min"),
        ("PRECTOTCORR", "Precipitación máxima (mm)", "max"),
        ("RH2M", "Humedad máxima (%)", "max"),
        ("WS10M", "Viento máximo (m/s)", "max")
    ]:
        serie = df[campo]
        print(f"{nombre}: {getattr(serie, funcion)():.2f}")

def analisis_anual(df):
    print("\nREPORTE ANUAL")
    resumen = df.groupby("YEAR").agg({
        "T2M": "mean",
        "T2M_MAX": "max",
        "T2M_MIN": "min",
        "PRECTOTCORR": "sum",
        "RH2M": "mean",
        "WS10M": "mean",
    })
    print(resumen.round(2))

def analisis_mensual(df):
    print("\nREPORTE MENSUAL")
    resumen = df.groupby("MONTH_NAME", observed=False).agg({
        "T2M": "mean",
        "PRECTOTCORR": ["sum", "mean"],
        "RH2M": "mean",
        "WS10M": "mean"
    })
    print(resumen.round(2))

def analisis_eventos(df):
    print("\nEVENTOS CLIMÁTICOS")
    for campo in ("T2M_MAX", "T2M_MIN", "PRECTOTCORR", "WS10M"):
        print(f"\nMayor {campo}:")
        print(df.nlargest(10, campo)[[campo]])
        print(f"\nMenor {campo}:")
        print(df.nsmallest(10, campo)[[campo]])

def correlaciones(df):
    print("\nCORRELACIONES")
    print(df.corr(numeric_only=True).round(2))
    for a,b in [("T2M","RH2M"),("T2M","PRECTOTCORR"),("T2M","WS10M"),("RH2M","PRECTOTCORR")]:
        c=df[[a,b]].corr().iloc[0,1]
        print(f"{a} vs {b}: {c:.2f} ({interpretar(c)})")

def interpretar(valor):
    if valor > 0.7: return "Fuerte correlación positiva"
    if valor > 0.5: return "Moderada correlación positiva"
    if valor > 0.3: return "Débil correlación positiva"
    if valor > -0.3: return "Sin correlación"
    if valor > -0.5: return "Débil correlación negativa"
    if valor > -0.7: return "Moderada correlación negativa"
    return "Fuerte correlación negativa"
