import os

import joblib
import numpy as np
from sklearn.ensemble import IsolationForest


def train_and_save_model():
    np.random.seed(42)

    # 95% Normal Traffic Baseline
    normal_failed = np.random.uniform(0, 2, 950)
    normal_reqs = np.random.uniform(1, 30, 950)
    normal_traffic = np.column_stack([normal_failed, normal_reqs])

    # 5% Anomaly Outliers
    anom_failed = np.random.uniform(10, 50, 50)
    anom_reqs = np.random.uniform(200, 1500, 50)
    anom_traffic = np.column_stack([anom_failed, anom_reqs])

    X_train = np.vstack([normal_traffic, anom_traffic])

    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(X_train)

    os.makedirs("models", exist_ok=True)
    model_path = os.path.join("models", "isolation_forest.joblib")
    joblib.dump(model, model_path)
    print("Model retrained successfully with 2D features!")


if __name__ == "__main__":
    train_and_save_model()
