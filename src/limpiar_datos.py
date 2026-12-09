from datetime import datetime, timedelta
import pandas as pd

# Los datos de NASA POWER tienen un encabezado descriptivo.
df = pd.read_csv("data/datos_climaticos.csv", skiprows=14)
df["DATE"] = df.apply(
    lambda fila: datetime(int(fila["YEAR"]), 1, 1) + timedelta(days=int(fila["DOY"]) - 1),
    axis=1
)
df = df.drop(columns=["YEAR", "DOY"])
columnas = ["DATE"] + [c for c in df.columns if c != "DATE"]
df = df[columnas]
df.to_csv("data/datos_limpios.csv", index=False)
print("Dataset limpio guardado.")
