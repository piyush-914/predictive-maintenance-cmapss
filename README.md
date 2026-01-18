
A predictive maintenance web application that estimates the **Remaining Useful Life (RUL)** of jet engines using NASA’s **CMAPSS turbofan engine dataset** and visualizes engine health through an interactive dashboard.

---

## 📌 Project Overview

This project combines:
- **Machine Learning** for RUL prediction
- **Web Technologies (HTML, CSS, JavaScript)** for visualization
- A backend ML pipeline that processes sensor time-series data and outputs actionable health insights

The goal is to help operators **anticipate engine failures early** and enable **proactive maintenance decisions**.

---

## 🧠 What the System Does

1. Uses historical sensor data to learn degradation patterns
2. Predicts Remaining Useful Life (RUL) for a selected engine
3. Converts RUL into a **Health Score (%)**
4. Visualizes engine health and degradation trends on a web dashboard

---

## 📂 Project Structure
cmapss-rul-dashboard/
│
├── train_FD001.txt # Training dataset (NASA CMAPSS)
├── test_FD001.txt # Test dataset
│── RUL_FD001.txt # Ground-truth RUL for test data
│
├── ml/
│ ├── lstm_rul_model.h5 
│ ├── model.py # Model training script
│ ├── scaler.pkl # scaled pkl file
│ └── feature_cols.pkl # Trained ML model (saved)
│
├── web/
│ ├── index.html # Main dashboard UI
│ ├── style.css # Styling for the web app
│ └── script.js # Frontend logic & interactions
│
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## ⚙️ How the ML Pipeline Works

### 1️⃣ Data Preprocessing
- Removes constant and non-informative sensors
- Normalizes sensor values
- Groups data by `engine_id`
- Computes RUL using:

RUL = max_cycle_of_engine − current_cycle


### 2️⃣ Model Training
- Uses time-series sensor data
- Trained using 4 layered LSTM Cells implemented through Tensorflow
- Learns degradation trends over engine cycles

### 3️⃣ Prediction
- Takes the latest available cycles for an engine
- Outputs predicted RUL
- Converts RUL into a **Health Score (0–100%)**

---

## 🖥️ Web Application Workflow

1. User selects an **Engine ID**
2. Backend fetches corresponding sensor history
3. ML model predicts RUL
4. Dashboard displays:
 - Remaining Useful Life (cycles)
 - Health Score (%)
 - Health status (🟢 Healthy / 🟡 Warning / 🔴 Critical)
 - Health vs Cycle graph

---

## 📊 Health Score Interpretation

| Health Score | Status |
|---|---|
| > 60% | 🟢 Healthy |
| 30–60% | 🟡 Maintenance Soon |
| < 30% | 🔴 Critical |

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt

2️⃣ Run the ML backend
python app/app.py

3️⃣ Open the Web App

Open web/index.html in your browser
(or access via the backend server if integrated)

🧪 Dataset Used

NASA CMAPSS Turbofan Engine Dataset

FD001 subset (single operating condition & fault mode)

🎯 Use Case

This system simulates a real-world predictive maintenance tool where:

Sensor data is continuously collected

Operators only need to select an engine

The system provides clear, interpretable health insights

🏆 Hackathon Context

This project was developed as part of a Predictive Intelligence / AI Hackathon, focusing on:

Model understanding

Clear visualization

Practical industrial relevance

📜 License

This project is for educational and hackathon purposes.


