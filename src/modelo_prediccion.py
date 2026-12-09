import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.preprocessing import StandardScaler


def entrenar_modelo(df):

    # Variables de entrada
    X = df[
        [
            "RH2M",
            "PRECTOTCORR",
            "WS10M"
        ]
    ]

    # Variable que queremos predecir
    y = df["T2M"]


    # Dividir datos
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    # ============================
    # MODELO ORIGINAL
    # ============================

    modelo = LinearRegression()

    modelo.fit(
        X_train,
        y_train
    )

    y_pred = modelo.predict(
        X_test
    )


    mae = mean_absolute_error(
        y_test,
        y_pred
    )

    mse = mean_squared_error(
        y_test,
        y_pred
    )

    rmse = np.sqrt(mse)

    r2 = r2_score(
        y_test,
        y_pred
    )


    # ============================
    # MODELO ESTANDARIZADO
    # ============================

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(
        X_train
    )

    X_test_scaled = scaler.transform(
        X_test
    )


    modelo_standard = LinearRegression()

    modelo_standard.fit(
        X_train_scaled,
        y_train
    )

    y_pred_standard = modelo_standard.predict(
        X_test_scaled
    )


    mae_standard = mean_absolute_error(
        y_test,
        y_pred_standard
    )

    mse_standard = mean_squared_error(
        y_test,
        y_pred_standard
    )

    rmse_standard = np.sqrt(
        mse_standard
    )

    r2_standard = r2_score(
        y_test,
        y_pred_standard
    )


    # ============================
    # RESULTADOS
    # ============================

    resultados = {

        # Datos para gráfico real vs predicho
        "y_test": y_test,
        "y_pred": y_pred,

        # Métricas modelo original
        "mae": mae,
        "mse": mse,
        "rmse": rmse,
        "r2": r2,

        # Coeficientes originales
        "coeficientes": modelo.coef_,
        "intercepto": modelo.intercept_,

        # Coeficientes estandarizados
        "coeficientes_estandarizados":
            modelo_standard.coef_,

        "variables": X.columns,

        # Métricas modelo estandarizado
        "mae_standard": mae_standard,
        "mse_standard": mse_standard,
        "rmse_standard": rmse_standard,
        "r2_standard": r2_standard
    }

    return resultados
