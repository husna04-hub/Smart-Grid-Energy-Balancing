# Smart Grid Energy Forecasting and Grid Balancing System

## 📌 Project Overview
This project implements a **machine learning-based smart grid energy management system** that forecasts solar power generation and simulates grid control decisions such as battery charging, battery discharging, and grid backup usage.

The system integrates **real solar plant generation data with NASA meteorological datasets** to improve forecasting accuracy and simulate intelligent grid stabilization strategies.

---

## 🎯 Objectives
- Forecast solar power generation using time-series machine learning models
- Integrate meteorological features from NASA POWER dataset
- Simulate smart grid control actions (battery & grid backup)
- Evaluate forecasting accuracy using MAE and RMSE
- Visualize grid balancing decisions and system behavior

---

## 📂 Dataset Description

### 1. Solar Generation Dataset
- 15-minute interval solar power generation data
- Features:
  - AC Power
  - Daily Yield
  - Total Yield
  - Plant ID

### 2. NASA POWER Meteorological Dataset
Downloaded via NASA POWER API:

**Features used:**
- Global Horizontal Irradiance (GHI)
- Temperature
- Wind Speed
- Humidity

📌 Due to dataset size and licensing, NASA data is not uploaded.  
Users can download from:  
https://power.larc.nasa.gov/

---

## ⚙️ Methodology

### 🔹 Feature Engineering
- Lag features (1-step, 24-step)
- Rolling mean features (24-step window)
- Temporal features (hour, day, month)

### 🔹 Machine Learning Model
- Random Forest Regressor
- Train-test temporal split (time series aware)

### 🔹 Evaluation Metrics
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Percentage Error (~4%)

---

## 🔋 Smart Grid Control Simulation

The system simulates grid balancing using:

- Battery charging when generation exceeds demand
- Battery discharging when generation is low
- Grid backup when battery is insufficient

### Control Actions Distribution:
- Grid Backup: 55.5%
- Charging Battery: 40.5%
- Discharging Battery: 3.9%

---

## 📊 Results

### Forecasting Performance:
- MAE ≈ 1163 kW
- RMSE ≈ 2119 kW
- Percentage Error ≈ 4%

### Visualizations:
- Solar Power Forecast vs Actual
- Grid Control Action Distribution
- Battery State-of-Charge Simulation

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib
- NASA POWER API
- Jupyter / Google Colab

---

## 🚀 How to Run

### 1. Install Dependencies
```bash
pip install pandas numpy scikit-learn matplotlib
Open: notebooks/smart_grid_forecasting.ipynb

---

📌 Future Work

Integrate real-time IoT sensor data from smart meters

Deploy forecasting model as an API for grid operators

Implement deep learning models (LSTM / Transformers)

Optimize battery scheduling using Reinforcement Learning

Create a web dashboard for grid monitoring

👩‍💻 Author

Husna Fathima
B.Tech ECE (VLSI Design & Technology), NIT WARANGAL
Research Interest: Smart Grids, Energy AI, Cyber-Physical Systems

