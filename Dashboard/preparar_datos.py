from pathlib import Path
import subprocess
import sys

import pandas as pd


def cargar_datos_dashboard():
    # La primera ejecución descarga y prepara el dataset desde NASA POWER.
    # Ejecutar Streamlit desde la carpeta raíz del repositorio.
    archivo = Path("data/datos_limpios.csv")
    if not archivo.exists():
        Path("data").mkdir(parents=True, exist_ok=True)
        subprocess.run([sys.executable, "src/descargar_datos.py"], check=True)
        subprocess.run([sys.executable, "src/limpiar_datos.py"], check=True)

    df = pd.read_csv(archivo, parse_dates=["DATE"])
    df.set_index("DATE", inplace=True)

    df["YEAR"] = df.index.year
    df["MONTH"] = df.index.month
    df["MONTH_NAME"] = df.index.month_name()
    meses = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December",
    ]
    df["MONTH_NAME"] = pd.Categorical(
        df["MONTH_NAME"], categories=meses, ordered=True
    )
    return df
