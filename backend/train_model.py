import os

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

from services.feature_engineering import FEATURE_COLUMNS


def generate_synthetic_logs(n_samples: int = 1000) -> pd.DataFrame:
    """Generates synthetic behavioral features for training."""
    np.random.seed(42)

    # 95% normal activity
    n_normal = int(n_samples * 0.95)
    normal_data = {
        "failed_login_count": np.random.poisson(lam=0.3, size=n_normal),
        "request_rate_per_min": np.random.normal(loc=15, scale=5, size=n_normal).clip(
            min=1
        ),
        "port": np.random.choice([80, 443, 22, 8080], size=n_normal),
        "is_failed_status": np.random.choice([0.0, 1.0], size=n_normal, p=[0.9, 0.1]),
        "is_denied_action": np.random.choice([0.0, 1.0], size=n_normal, p=[0.95, 0.05]),
        "hour_of_day": np.random.randint(8, 18, size=n_normal),
    }

    # 5% anomalous activity
    n_anom = n_samples - n_normal
    anom_data = {
        "failed_login_count": np.random.randint(10, 50, size=n_anom),
        "request_rate_per_min": np.random.normal(loc=300, scale=50, size=n_anom),
        "port": np.random.choice([22, 3389, 4444], size=n_anom),
        "is_failed_status": np.random.choice([0.0, 1.0], size=n_anom, p=[0.2, 0.8]),
        "is_denied_action": np.random.choice([0.0, 1.0], size=n_anom, p=[0.3, 0.7]),
        "hour_of_day": np.random.randint(0, 5, size=n_anom),
    }

    df_normal = pd.DataFrame(normal_data)
    df_anom = pd.DataFrame(anom_data)
    return pd.concat([df_normal, df_anom], ignore_index=True)


def train_and_save_model():
    print("Generating synthetic network behavior data...")
    df = generate_synthetic_logs()

    print("Training Isolation Forest model...")
    model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
    model.fit(df[FEATURE_COLUMNS])

    os.makedirs("models", exist_ok=True)
    model_path = os.path.join("models", "isolation_forest.joblib")
    joblib.dump(model, model_path)
    print(f"Model successfully saved to {model_path}")


if __name__ == "__main__":
    train_and_save_model()
