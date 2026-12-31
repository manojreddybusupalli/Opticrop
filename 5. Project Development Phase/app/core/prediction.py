import numpy as np

def make_prediction(model, n, p, k, temperature, humidity, ph, rainfall):
    """
    Executes model inference given soil and weather parameters.
    """
    if model is None:
        raise ValueError("Model is not loaded. Please run train_model.py first.")
        
    features = np.array([[n, p, k, temperature, humidity, ph, rainfall]])
    prediction = model.predict(features)[0]
    return prediction.upper()
