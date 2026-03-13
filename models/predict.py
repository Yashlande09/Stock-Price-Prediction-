import joblib

def predict_price(value):
    model = joblib.load("models/saved_models/rf_model.pkl")
    prediction = model.predict([[value]])
    return prediction[0]