import pandas as pd
import logging
import joblib

from preprocess import prepare_features
from utils import setup_logging


def load_model(path="models/model.pkl"):
    logging.info(f"Cargando modelo desde {path}")
    return joblib.load(path)


def load_new_data(path: str) -> pd.DataFrame:
    logging.info(f"Cargando datos nuevos desde {path}")
    return pd.read_csv(path)


def make_predictions(model, df: pd.DataFrame) -> pd.DataFrame:
    logging.info("Preparando datos para predicción.")
    X = prepare_features(df.copy())

    logging.info("Generando predicciones.")
    preds = model.predict(X)

    df["RainToday_Pred"] = preds
    logging.info("Predicciones generadas correctamente.")

    return df


def main():
    setup_logging()

    model = load_model()

    new_df = load_new_data("data/new_weather.csv")
    result_df = make_predictions(model, new_df)

    print("\n=== Predicciones ===")
    print(result_df[["Date", "RainToday_Pred"]] if "Date" in result_df.columns else result_df.head())


if __name__ == "__main__":
    main()
