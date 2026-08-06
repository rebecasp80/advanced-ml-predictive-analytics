# 🌧️ Rain Prediction Australia — Machine Learning Project

Proyecto de predicción de lluvia en Australia utilizando técnicas de Machine Learning, preprocesamiento avanzado, visualización automática, logging profesional y pipeline modular en Python.

Este proyecto forma parte del portafolio profesional de Ingeniería de IA Generativa y Machine Learning de Rebeca Soto.

---

## 🎯 Objetivo

Construir un sistema completo de predicción meteorológica que:

Preprocesa datos reales del clima

Entrena un modelo de clasificación (Random Forest)

Genera métricas y gráficos automáticamente

Guarda el modelo entrenado (model.pkl)

Permite realizar predicciones nuevas con predict.py

Mantiene una estructura profesional y escalable

---

## 🧠 Tecnologías utilizadas

Python 3.10

Pandas, NumPy

Scikit-learn

Matplotlib, Seaborn

Joblib

Logging profesional

Pipelines y ColumnTransformer

Estructura modular de proyecto ML

---

## 📂 Estructura del proyecto

rain-prediction-australia-ml/

│

├── src/

│   ├── train_model.py

│   ├── predict.py

│   ├── preprocess.py

│   ├── utils.py

│

├── data/

│   ├── weather.csv

│   ├── new_weather.csv

│

├── models/

│   ├── model.pkl

│

├── images/

│   ├── confusion_matrix.png

│   ├── feature_importance.png

│   ├── class_distribution.png

│

├── logs/

│   ├── training.log

│

├── LICENSE

└── README.md

---

## 🚀 Ejecución

Entrenar el modelo:

python src/train_model.py

Realizar predicciones nuevas:

python src/predict.py

---

## 👩‍💻 Autora

Proyecto desarrollado por Rebeca Soto como parte de su portafolio profesional de Ingeniería de IA generativa y Machine Learning.

---

## 🪄 Licencia

Este proyecto se distribuye bajo la licencia MIT.

Consulta el archivo LICENSE para más detalles.
