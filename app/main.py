from fastapi import FastAPI, Request
from .anomaly import detect_anomalies, data_buffer
import pandas as pd

app = FastAPI()

@app.post("/ingest")
async def ingest_data(request: Request):
    payload = await request.json()
    value = payload.get("value")
    if value is not None:
        data_buffer.append(value)
        result = detect_anomalies()
        return {"anomaly": result}
    return {"error": "Value not provided"}

@app.get("/anomalies")
def get_anomalies():
    if not data_buffer:
        return {"anomalies": []}
    mean = pd.Series(data_buffer).mean()
    std = pd.Series(data_buffer).std()
    anomalies = [x for x in data_buffer if abs(x - mean) > 2 * std]
    return {"anomalies": anomalies}
