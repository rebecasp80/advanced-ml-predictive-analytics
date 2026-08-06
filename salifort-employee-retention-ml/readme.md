# 🚗 Salifort Motors – Proyecto de Retención de Empleados

## 📘 Descripción general
Este proyecto analiza los factores que influyen en la rotación de empleados en **Salifort Motors** y desarrolla un modelo predictivo para anticipar la salida del personal.  
El objetivo es mejorar la satisfacción laboral y optimizar la gestión de Recursos Humanos mediante decisiones basadas en datos.

---

## 🧩 Objetivos del proyecto
- Identificar las variables que más afectan la rotación de empleados.  
- Construir modelos predictivos para estimar la probabilidad de salida.  
- Proponer estrategias para mejorar la retención y el bienestar laboral.  

---

## 🧠 Metodología PACE
El proyecto sigue la metodología **PACE (Plan, Analyze, Construct, Execute)**:

| Etapa | Descripción |
|-------|--------------|
| **Plan** | Revisión del contexto empresarial y preparación del dataset (14 999 registros, 10 variables). |
| **Analyze** | Exploración de datos, correlaciones y visualizaciones clave. |
| **Construct** | Creación y evaluación de modelos predictivos (Regresión Logística, Árbol, Random Forest, XGBoost). |
| **Execute** | Interpretación de resultados y recomendaciones estratégicas. |

---

## 📊 Principales hallazgos
- Los empleados con **baja satisfacción** y **exceso de proyectos** son los más propensos a abandonar la empresa.  
- El modelo **Random Forest** obtuvo el mejor rendimiento (F1 ≈ 0.90, AUC ≈ 0.96).  
- Las variables más influyentes fueron:  
  `satisfaction_level`, `number_project`, `average_monthly_hours`, `last_evaluation`, `tenure`.

---

## 🧰 Herramientas utilizadas
- **Python** (pandas, seaborn, scikit‑learn, xgboost)  
- **Jupyter Notebook**  
- **Tableau** (visualizaciones complementarias)  
- **GitHub** (control de versiones y documentación)

---

## 📁 Estructura del repositorio

salifort-motors-employee-retention/

├─ data/

│  └─ HR_capstone_dataset.csv

├─ notebooks/

│  └─ salifort_retention_model.ipynb

├─ docs/

│  ├─ PACE_Salifort_Motors_Employee_Retention.docx

│  └─ Executive_Summary_Salifort_Motors.pdf

├─ images/

│  ├─ 01_dataset_head.jpeg

│  ├─ 02_target_distribution.jpeg

│  ├─ ...

│  └─ 12_roc_curve.jpeg

├─ README.md

└─ requirements.txt

---

## 📈 Resultados visuales
Las visualizaciones clave incluyen:
- Distribución de empleados (`02_target_distribution.jpeg`)  
- Mapa de correlaciones (`03_correlation_heatmap.jpeg`)  
- Carga laboral vs. rotación (`04_hours_vs_projects.jpeg`)  
- Importancia de variables (`09_feature_importance.jpeg`)  
- Curva ROC del modelo (`12_roc_curve.jpeg`)

---

## 💡 Conclusiones y recomendaciones
- Limitar el número de proyectos por empleado.  
- Monitorear la satisfacción laboral de forma continua.  
- Promover descansos y equilibrio entre carga de trabajo y horas mensuales.  
- Revisar políticas de promoción y reconocimiento.  
- Integrar el modelo en dashboards de RRHH para predicciones en tiempo real.

---

## 🏁 Autor
Proyecto desarrollado por Rebeca Soto como parte de su portafolio profesional de análisis de datos y modelado predictivo.

📅 Julio 2026  

📍 Mijas, Andalucía, España

---

## 🪄 Licencia
Este proyecto se distribuye bajo la licencia **MIT**.  
Consulta el archivo `LICENSE` para más detalles.
