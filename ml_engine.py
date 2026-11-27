import os
import joblib
import pandas as pd
import numpy as np
from config import Config

_model = None
_model_columns = None
_metadata_cache = None


def load_ml_artifacts():
    global _model, _model_columns
    if _model is None or _model_columns is None:
        model_path = os.path.join(Config.ML_DIR, "models", "price_model.pkl")
        cols_path = os.path.join(Config.ML_DIR, "models", "columns.pkl")
        if os.path.exists(model_path) and os.path.exists(cols_path):
            _model = joblib.load(model_path)
            _model_columns = joblib.load(cols_path)
    return _model, _model_columns


def get_market_options():
    global _metadata_cache
    if _metadata_cache is not None:
        return _metadata_cache

    csv_path = Config.DATA_CSV_PATH
    if not os.path.exists(csv_path):
        csv_path = os.path.join(Config.ML_DIR, "data.csv")

    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path, usecols=["Commodity", "State", "Min Price", "Max Price", "Modal Price"]).dropna()
        commodities = sorted(df["Commodity"].astype(str).unique().tolist())
        states = sorted(df["State"].astype(str).unique().tolist())
        _metadata_cache = {
            "commodities": commodities,
            "states": states,
            "rows": int(len(df)),
        }
    else:
        _metadata_cache = {
            "commodities": ["Potato", "Tomato", "Onion", "Apple", "Wheat", "Rice"],
            "states": ["Gujarat", "Maharashtra", "Punjab", "Delhi", "Haryana"],
            "rows": 0,
        }
    return _metadata_cache


def predict_python_ml(commodity: str, state: str, min_price_quintal: float, max_price_quintal: float):
    model, model_columns = load_ml_artifacts()
    if model is not None and model_columns is not None:
        input_df = pd.DataFrame(
            [
                {
                    "Commodity": commodity,
                    "State": state,
                    "Min Price": float(min_price_quintal),
                    "Max Price": float(max_price_quintal),
                }
            ]
        )
        input_df = pd.get_dummies(input_df, columns=["Commodity", "State"])
        input_df = input_df.reindex(columns=model_columns, fill_value=0)
        pred = float(model.predict(input_df)[0])
        return round(pred, 2), "python_random_forest"

    # Fallback statistical midpoint if pickle missing
    midpoint = (float(min_price_quintal) + float(max_price_quintal)) / 2.0
    return round(midpoint, 2), "statistical_midpoint_fallback"
