# Real-Time Anomaly Detection System

A FastAPI and Streamlit-powered app for real-time anomaly detection using IsolationForest.

## Features
- Real-time data ingest and anomaly scoring via REST API
- Live Streamlit dashboard for visualization
- Scalable, modular codebase

## How to Run

### Backend
```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload


cd dashboard
pip install streamlit requests
streamlit run dashboard.py




--------------------------------------------

---

### 7️⃣ **How to Run & Test**

1. Open a terminal, run backend:
    ```bash
    cd real-time-anomaly-detector/app
    pip install -r requirements.txt
    uvicorn main:app --reload
    ```
2. Open a new terminal, run dashboard:
    ```bash
    cd real-time-anomaly-detector/dashboard
    pip install streamlit requests
    streamlit run dashboard.py
    ```
3. Open Streamlit in your browser, use the slider to send data, and see anomalies appear!

---

### 8️⃣ **Push to GitHub**
- Initialize a new repo:  
  `git init`
- Commit all files:  
  `git add . && git commit -m "Initial real-time anomaly detector"`
- Create on GitHub, then push:  
  `git remote add origin ...`  
  `git push -u origin main'






------------------------------
Real-Time Anomaly Detection System: What Does It Actually Do?
This project is a mini real-world data monitoring platform that detects unusual patterns (“anomalies”) in data as it streams in—instantly.

How it works:
Data Ingestion:

You (or another system) can send numerical data points to the backend via a REST API (for example: sensor readings, server stats, transactions).

Each new data point is added to a rolling buffer (“streaming window”).

Anomaly Detection:

For every new value, the system checks if it looks “weird” compared to recent data.

It uses an ML model called Isolation Forest (great for unsupervised anomaly detection) to score the latest batch of data.

If the newest value is flagged as “anomalous,” it’s highlighted.

Live Visualization:

The Streamlit dashboard lets you simulate sending data, see all recent values, and instantly view which ones the system marks as anomalies.

Anomalies are highlighted on the chart and in a separate list.

What’s the real-world value?
General-purpose alerting:

You can adapt this for real-time fraud monitoring, network/server outage detection, industrial sensor failures, or any “unusual activity” alerting.

Hands-on demo:

This project proves you can combine data streaming, ML, REST APIs, and web visualization—all key Palantir and modern data engineering skills.

Stack Recap
Backend: FastAPI (Python) for REST API

ML: Isolation Forest from Scikit-learn for anomaly detection

Dashboard: Streamlit (Python) for interactive visualization and data input

Modularity: Separation between data processing (backend) and visualization (frontend), showing real software engineering

In short:
You built a simple but real data monitoring platform that ingests live data, analyzes it on the fly with ML, and visually alerts the user to anything “strange”
