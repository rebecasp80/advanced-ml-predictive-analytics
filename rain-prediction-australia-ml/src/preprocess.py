import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer


# ============================
# 1. Definición de columnas
# ============================

NUMERIC_FEATURES = [
    "MinTemp","MaxTemp","Rainfall","Evaporation","Sunshine",
    "WindGustSpeed","WindSpeed9am","WindSpeed3pm",
    "Humidity9am","Humidity3pm","Pressure9am","Pressure3pm",
    "Cloud9am","Cloud3pm","Temp9am","Temp3pm"
]

CATEGORICAL_FEATURES = [
    "Location","WindGustDir","WindDir9am","WindDir3pm",
    "RainYesterday","Season"
]


# ============================
# 2. Preprocesador
# ============================

def build_preprocessor():
    """Construye el preprocesador para variables numéricas y categóricas."""

    numeric_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown="ignore")

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, NUMERIC_FEATURES),
            ("cat", categorical_transformer, CATEGORICAL_FEATURES)
        ]
    )

    return preprocessor


# ============================
# 3. Transformación de datos nuevos
# ============================

def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Asegura que el DataFrame tenga todas las columnas necesarias
    antes de aplicar el preprocesador.
    """

    # Si falta alguna columna, la añadimos con valores nulos
    for col in NUMERIC_FEATURES + CATEGORICAL_FEATURES:
        if col not in df.columns:
            df[col] = None

    # Eliminamos RainToday si aparece (para predicciones)
    if "RainToday" in df.columns:
        df = df.drop("RainToday", axis=1)

    return df
