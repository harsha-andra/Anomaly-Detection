import streamlit as st
import requests
import numpy as np

st.title("Real-Time Anomaly Detector")

if "history" not in st.session_state:
    st.session_state.history = []

value = st.slider("Send new data point", -10, 10, 0)
if st.button("Ingest"):
    r = requests.post("http://localhost:8000/ingest", json={"value": value})
    st.session_state.history.append((value, r.json().get("anomaly", False)))

data = np.array([x[0] for x in st.session_state.history])
labels = np.array([x[1] for x in st.session_state.history])

st.line_chart(data)
st.write("Anomalies:", [d for d, a in zip(data, labels) if a])
