import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.ensemble import RandomForestClassifier

from preprocess import build_preprocessor, NUMERIC_FEATURES, CATEGORICAL_FEATURES
from utils import setup_logging


def load_data(path: str) -> pd.DataFrame:
    logging.info(f"Cargando dataset desde {path}")
    return pd.read_csv(path)


def save_model(model, path="models/model.pkl"):
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, path)
    logging.info(f"Modelo guardado en {path}")


def save_plot(fig, filename):
    os.makedirs("images", exist_ok=True)
    fig.savefig(f"images/{filename}", bbox_inches="tight")
    plt.close(fig)
    logging.info(f"Gráfico guardado: images/{filename}")


def plot_confusion_matrix(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred)

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
    ax.set_title("Confusion Matrix")
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

    save_plot(fig, "confusion_matrix.png")


def plot_class_distribution(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(x=df["RainToday"], palette="viridis", ax=ax)
    ax.set_title("Class Distribution (RainToday)")
    save_plot(fig, "class_distribution.png")


def plot_feature_importance(model):
    cat_features = model["preprocessor"].named_transformers_["cat"].get_feature_names_out(CATEGORICAL_FEATURES)
    feature_names = NUMERIC_FEATURES + list(cat_features)

    importances = model["classifier"].feature_importances_

    sorted_idx = importances.argsort()[::-1]
    top_features = [feature_names[i] for i in sorted_idx[:20]]
    top_importances = importances[sorted_idx[:20]]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top_features[::-1], top_importances[::-1], color="skyblue")
    ax.set_title("Top 20 Feature Importances")

    save_plot(fig, "feature_importance.png")


def train_model(df: pd.DataFrame):
    logging.info("Iniciando entrenamiento del modelo.")

    X = df.drop("RainToday", axis=1)
    y = df["RainToday"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    preprocessor = build_preprocessor()

    model = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(random_state=42))
    ])

    model.fit(X_train, y_train)
    logging.info("Modelo entrenado correctamente.")

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    logging.info(f"Accuracy: {acc}")

    logging.info("Generando gráficos...")
    plot_confusion_matrix(y_test, y_pred)
    plot_class_distribution(df)
    plot_feature_importance(model)

    logging.info("Guardando modelo...")
    save_model(model)

    logging.info("Entrenamiento finalizado.")

    print("\n=== Accuracy ===")
    print(acc)

    print("\n=== Classification Report ===")
    print(classification_report(y_test, y_pred))

    return model


def main():
    setup_logging()
    df = load_data("data/weather.csv")
    train_model(df)


if __name__ == "__main__":
    main()
