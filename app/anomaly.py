from sklearn.ensemble import IsolationForest

# In-memory buffer to store latest data points (simulate streaming)
data_buffer = []

def detect_anomalies(window=20):
    if len(data_buffer) < window:
        return False  # Not enough data yet
    model = IsolationForest(contamination=0.1)
    X = [[x] for x in data_buffer[-window:]]
    y_pred = model.fit_predict(X)
    return y_pred[-1] == -1  # Is the latest point anomalous?
