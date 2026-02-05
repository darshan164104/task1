# model.py
import joblib
import numpy as np

model = joblib.load("saved_model/house_price_model.pkl")

def predict_price(features):
    """
    Input: features should be a list or 2D array
    Output: predicted house price
    """
    features = np.array(features).reshape(1, -1)
    pred = model.predict(features)
    return float(pred[0])
