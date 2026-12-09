import pandas as pd

def cargar_datos_dashboard():

    df = pd.read_csv(
        "data/datos_limpios.csv",
        parse_dates=["DATE"]
    )

    df.set_index("DATE", inplace=True)

    df["YEAR"] = df.index.year
    df["MONTH"] = df.index.month
    df["MONTH_NAME"] = df.index.month_name()

    orden_meses = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    df["MONTH_NAME"] = pd.Categorical(
        df["MONTH_NAME"],
        categories=orden_meses,
        ordered=True
    )

    return df

    return df
