# 🚕 Proyecto Automatidata – NYC Taxi Data Analysis (EDA + Machine Learning)

Análisis exploratorio, modelado predictivo y visualización de datos para la **Comisión de Taxis y Limusinas de Nueva York (TLC NYC)**.  

Este proyecto forma parte del portafolio profesional de **Análisis Avanzado de Datos**, demostrando cómo transformar datos reales en insights accionables mediante técnicas de análisis y machine learning.

---

## 🎯 Objetivo del Proyecto

Analizar patrones de tarifas, distancias y propinas para optimizar estrategias de negocio y entender el comportamiento de los usuarios del servicio de taxis.  

El proyecto combina **EDA, pruebas estadísticas y modelos predictivos** para generar conclusiones prácticas y visualizaciones ejecutivas.

---

## 📁 Estructura del Repositorio

📘 Notebooks

-Automatidata_EDA.ipynb  
 
-Automatidata_AB_Test.ipynb  

-Automatidata_TLC_MLR.ipynb  

-Automatidata_TLC_RandomForest_XGBoost.ipynb

Exploración inicial del dataset, detección de anomalías, limpieza, análisis temporal y geográfico, y visualizaciones en Python.

-Automatidata_Modelos.ipynb  

Modelos predictivos:

-Regresión lineal múltiple (MLR) para predicción de tarifas.

-Random Forest y XGBoost para clasificación de propinas generosas (≥ 20 %).

-Incluye métricas, matrices de confusión, importancia de variables y comparación de rendimiento.


📄 Documentación (docs/)

-PACE_Automatidata_TLC.pdf

-Documento estratégico PACE actualizado.

-Resumen_ejecutivo_Automatidata.pptx 

-Presentación profesional con visualizaciones y conclusiones.

-Capturas utilizadas en la presentación (Tableau + Python).

-Análisis_Taxi_Trip_2017.twbx – Workbook de Tableau con todas las visualizaciones del proyecto.


🖼️ Visualizaciones (images/)

-Estructura del dataset.

-Distancia vs importe (antes y después de limpieza).

-Outliers y registros nulos.

-Distribución de tarifas.

-Mapa de ubicaciones.

-Comparación de modelos (F1 Score).

-Importancia de variables.


---

## 🛠️ Tecnologías utilizadas

-Python: pandas, numpy, seaborn, matplotlib, scikit-learn, XGBoost

-Tableau Public: dashboards interactivos

-Google Colab: ejecución de notebooks

-GitHub: control de versiones y portafolio profesional


---

## 📊 Principales hallazgos del análisis

🔹 Limpieza y EDA

-Outliers detectados: distancias = 0, tarifas negativas y duraciones imposibles.

-La mayoría de viajes se sitúan entre 2–5 millas y 5–15 USD.

-Patrones temporales claros: mayor actividad miércoles–sábado; menor en verano y domingos.

-Amplia dispersión geográfica en drop-off locations.

🔹 Prueba A/B – Tipo de pago

-Valor p < 0.05 → los pagos con tarjeta tienden a ser más altos.

-Mayor dispersión y valores extremos en pagos con tarjeta.

🔹 Modelo de regresión (MLR) – Predicción de tarifas

-MAE = 1.74 USD, RMSE = 3.25 USD, R² = 0.903.

-Variables más influyentes: distancia y duración del viaje.

-Residuos simétricos → ausencia de sesgo.

🔹 Modelos de clasificación – Propinas generosas

-Random Forest y XGBoost alcanzan F1 ≈ 0.75.

-Variables clave: distancia, tarifa, RatecodeID, zonas y franjas horarias.

-Permiten estimar la probabilidad de propina generosa antes del viaje.


---

## 📌 Métrica principal: F1 Score  

Se seleccionó F1 como métrica principal porque equilibra precisión y recall, evitando favorecer un tipo de error sobre otro y alineándose con las implicaciones éticas del proyecto.


---

## 🚀 Próximos pasos

-Integrar modelos predictivos en dashboards operativos.

-Añadir variables externas (clima, tráfico, eventos).

-Validar modelos con datos recientes (2024–2025).

-Documentar criterios de limpieza y decisiones de modelado.

-Preparar recomendaciones estratégicas para la TLC.


---

## 👩‍💻 Autora

Proyecto desarrollado por Rebeca Soto como parte de su portafolio profesional de análisis de datos y modelado predictivo.

---

## 🪄 Licencia
Este proyecto se distribuye bajo la licencia **MIT**.  

Consulta el archivo `LICENSE` para más detalles.