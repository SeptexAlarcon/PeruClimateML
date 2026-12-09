from datetime import datetime, timedelta
from io import StringIO
from pathlib import Path
import pandas as pd

# Buscar el encabezado real, porque NASA POWER incluye metadatos
# cuya cantidad de líneas puede variar entre respuestas.
archivo = Path("data/datos_climaticos.csv")
lineas = archivo.read_text(encoding="utf-8-sig").splitlines()
inicio = next(
    (i for i, linea in enumerate(lineas) if linea.startswith("YEAR,DOY,")),
    None,
)
if inicio is None:
    raise ValueError("No se encontró el encabezado YEAR,DOY en los datos NASA POWER.")

df = pd.read_csv(StringIO("\n".join(lineas[inicio:])))
df["DATE"] = df.apply(
    lambda fila: datetime(int(fila["YEAR"]), 1, 1) + timedelta(days=int(fila["DOY"]) - 1),
    axis=1,
)
df = df.drop(columns=["YEAR", "DOY"])
df = df[["DATE"] + [c for c in df.columns if c != "DATE"]]
Path("data").mkdir(exist_ok=True)
df.to_csv("data/datos_limpios.csv", index=False)
print(f"Dataset limpio guardado: {len(df)} registros.")
