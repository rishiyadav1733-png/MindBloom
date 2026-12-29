
<div align="center">

# 🌱 MindBloom
### Student Mental Health Prediction

*Understanding student well-being through Machine Learning.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)

[![Live Demo](https://img.shields.io/badge/🚀_Launch-MindBloom-2EA44F?style=for-the-badge)](https://mindbloom-h7f0.onrender.com/)

---

[Overview](#-project-overview) •
[Dataset](#-dataset) •
[Workflow](#-project-workflow) •
[Performance](#-model-performance) •
[Live Demo](#-live-demo)

</div>

## 🌿 Project Overview

MindBloom is an end-to-end machine learning project that predicts student mental health scores based on social media usage, lifestyle habits, academic activities and stress levels.

The project combines data analysis, machine learning and web deployment to deliver an accessible prediction experience.

## 📊 Performance Highlights

<div align="center">

| 🎯 Test R² | 📉 MAE | 📈 RMSE | 🏆 Best Model |
|:---:|:---:|:---:|:---:|
| **87.80%** | **0.3465** | **0.4629** | **Random Forest** |

</div>

## 📁 Dataset

| Attribute | Details |
|---|---|
| Total Records | 5,000 |
| Input Features | 12 |
| Target Variable | Mental_Health_Score |
| Problem Type | Supervised Regression |
| Train-Test Split | 70:30 |

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Raw Dataset] --> B[Exploratory Data Analysis]
    B --> C[Data Cleaning]
    C --> D[Feature Engineering]
    D --> E[Train-Test Split]
    E --> F[Preprocessing Pipeline]
    F --> G[Model Training]
    G --> H[Hyperparameter Tuning]
    H --> I[Model Evaluation]
    I --> J[Best Model Selection]
    J --> K[Model Serialization]
    K --> L[Web Deployment]
```

## 🧠 Methodology

<details>
<summary><b>01 — Exploratory Data Analysis</b></summary>

- Numerical and categorical feature analysis
- Distribution and correlation analysis
- Identification of outliers and skewness
- Understanding relationships between features and target

</details>

<details>
<summary><b>02 — Data Preprocessing</b></summary>

- Data cleaning and feature engineering
- Feature scaling
- Categorical encoding
- Pipeline and ColumnTransformer

</details>

<details>
<summary><b>03 — Model Training</b></summary>

- Linear Regression
- Random Forest Regressor
- Hyperparameter tuning using RandomizedSearchCV

</details>

<details>
<summary><b>04 — Model Evaluation</b></summary>

- Training and testing R²
- Mean Absolute Error
- Root Mean Squared Error
- Model comparison and selection

</details>

## 📈 Model Performance

| Model | Train R² | Test R² | MAE | RMSE |
|---|---:|---:|---:|---:|
| Linear Regression | 0.7237 | 0.7398 | 0.5362 | 0.6760 |
| **Random Forest 🏆** | **0.9809** | **0.8780** | **0.3465** | **0.4629** |
| Tuned Random Forest | 0.9547 | 0.8652 | 0.3687 | 0.4865 |

### Model Comparison

```text
Test R² Score

Linear Regression     ███████████████░░░░░  73.98%
Random Forest         ██████████████████░░  87.80%
Tuned Random Forest   █████████████████░░░  86.52%
```

### Key Findings

- Random Forest achieved the highest test R² of 0.8780.
- The model explained 87.8% of the variation in test scores.
- Hyperparameter tuning reduced the training-testing performance gap but did not improve test accuracy as measured by R².
- The default Random Forest was selected based on its superior test performance.

## 🚀 Live Demo

<div align="center">

### Experience MindBloom

Enter student lifestyle and behavioral information to generate a mental health score prediction.

[![Try MindBloom](https://img.shields.io/badge/Try_MindBloom-Live_Application-2EA44F?style=for-the-badge)](https://mindbloom-h7f0.onrender.com/)

*Hosted on Render. The initial request may take a moment due to cold starts.*

</div>

## 🛠️ Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Joblib](https://img.shields.io/badge/Joblib-555555?style=flat-square)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github)
![Render](https://img.shields.io/badge/Render-000000?style=flat-square&logo=render)

</div>

## ⚠️ Disclaimer

MindBloom is an educational machine learning project. Its predictions are not intended for clinical assessment, medical diagnosis or professional mental health advice.

## 👨‍💻 Author

<div align="center">

### Rishi Yadav

*Data Science & Machine Learning Enthusiast*

[![GitHub](https://img.shields.io/badge/GitHub-Connect-181717?style=for-the-badge&logo=github)](https://github.com/rishiyadav1733-png)

---

⭐ If you find this project useful, consider starring the repository.

**Built with Python, Machine Learning and curiosity. 🌱**

</div>
