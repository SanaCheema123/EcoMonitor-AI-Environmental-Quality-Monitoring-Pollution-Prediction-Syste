# 🌍 EcoMonitor AI: Environmental Quality Monitoring & Pollution Prediction System
[screen-capture.webm](https://github.com/user-attachments/assets/0681c03a-4543-4fdf-8402-7d7de4558220)

## 📌 Project Overview

**EcoMonitor AI** is an AI-powered Environmental Quality Monitoring and Pollution Prediction System developed for environmental scientists, researchers, policymakers, and urban planners.

The system integrates environmental analytical data and machine learning techniques to:

* Monitor environmental quality indicators
* Analyze pollution patterns
* Predict pollution levels
* Classify environmental quality categories
* Identify pollution hotspots
* Support environmental decision-making

The project uses the **Air Quality and Pollution Assessment Dataset** from Kaggle and provides an interactive dashboard for environmental analytics and visualization.

---

# 🎯 Project Objectives

The main objectives of this project are:

* Monitor environmental quality using analytical data
* Predict Air Quality Index (AQI)
* Classify pollution categories
* Analyze pollutant concentrations
* Detect pollution hotspots
* Support environmental management decisions
* Provide interactive visual dashboards

---

# 📂 Dataset

### Dataset Name

Air Quality and Pollution Assessment Dataset

### Source

Kaggle

### Dataset Features

| Feature            | Description                 |
| ------------------ | --------------------------- |
| Temperature        | Ambient temperature         |
| Humidity           | Relative humidity           |
| PM2.5              | Fine particulate matter     |
| PM10               | Coarse particulate matter   |
| NO2                | Nitrogen Dioxide            |
| SO2                | Sulfur Dioxide              |
| CO                 | Carbon Monoxide             |
| O3                 | Ozone                       |
| AQI                | Air Quality Index           |
| Pollution Category | Environmental quality class |

---

# 🏗 Project Architecture

Dataset
↓
Data Preprocessing
↓
Feature Engineering
↓
Machine Learning Models
↓
AQI Prediction
↓
Pollution Classification
↓
Environmental Analytics
↓
Interactive Dashboard
↓
Decision Support System

---

# 🤖 Machine Learning Models

## Regression Model

Used for:

* AQI Prediction
* Environmental Quality Score Prediction

Algorithms:

* Random Forest Regressor
* Gradient Boosting Regressor
* XGBoost Regressor

### Evaluation Metrics

* R² Score
* MAE
* RMSE

---

## Classification Model

Used for:

* Pollution Category Prediction

Algorithms:

* Random Forest Classifier
* Gradient Boosting Classifier
* XGBoost Classifier

### Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1 Score

---

# 📊 Dashboard Features

## Dashboard

Provides:

* Environmental Summary
* Total Records
* Monitoring Locations
* Average AQI
* Model Accuracy
* AQI Prediction Score

---

## Pollution Prediction

Users can:

* Input environmental parameters
* Predict AQI
* Predict pollution category
* Evaluate environmental quality

---

## Environmental Monitoring

Features:

* Air Quality Analysis
* Pollutant Monitoring
* AQI Tracking
* Environmental Health Assessment

---

## Analytics

Includes:

* Pollutant Distribution
* AQI Trends
* Environmental Quality Statistics
* Comparative Analysis

---

## GIS Visualization

Displays:

* Pollution Hotspots
* Environmental Risk Areas
* Geospatial AQI Mapping
* Location-based Analysis

---

## ML Analytics

Provides:

* Model Comparison
* Classification Performance
* Regression Performance
* Feature Importance Analysis

---

## Reports

Generates:

* Environmental Assessment Reports
* AQI Reports
* Pollution Analysis Reports
* Monitoring Summaries

---

# 📁 Project Structure

EcoMonitor_AI/

├── app/

│ ├── app.py

│ ├── assets/

│ │ └── style.css

│ ├── components/

│ │ ├── sidebar.py

│ │ ├── data_loader.py

│ │ └── styles.py

│ └── pages/

│ ├── dashboard.py

│ ├── pollution_prediction.py

│ ├── environmental_monitoring.py

│ ├── analytics.py

│ ├── gis_visualization.py

│ ├── ml_analytics.py

│ ├── reports.py

│ └── about.py

├── data/

│ ├── raw/

│ └── processed/

├── models/

│ ├── pollution_classifier.pkl

│ └── aqi_regressor.pkl

├── outputs/

│ ├── reports/

│ └── visualizations/

├── src/

│ ├── data_preprocessing.py

│ ├── feature_engineering.py

│ ├── train_model.py

│ └── generate_sample_data.py

├── requirements.txt

└── README.md

---

# ⚙ Installation

## Step 1

Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2

Train Models

```bash
py src/train_model.py
```

## Step 3

Launch Dashboard

```bash
py -m streamlit run app/app.py
```

---

# 📈 Expected Results

The system can:

* Predict AQI accurately
* Classify pollution levels
* Detect pollution hotspots
* Analyze pollutant concentrations
* Support environmental policy decisions
* Monitor environmental quality trends

---

# 🌱 Applications

* Environmental Monitoring Agencies
* Smart Cities
* Urban Planning
* Pollution Control Boards
* Environmental Research
* Public Health Organizations
* Sustainability Projects

---

# 🛠 Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Plotly
* Matplotlib
* Folium GIS
* OpenPyXL

---

# 👨‍🔬 Project Title

AI-Driven Environmental Quality Monitoring and Pollution Prediction Using Multi-Source Analytical Data

---

# 📄 License

Educational and Research Use Only

Developed for Environmental Science, Environmental Analytical Chemistry, and Analytical Chemistry Research Applications.
