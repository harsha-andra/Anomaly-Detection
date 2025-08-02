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