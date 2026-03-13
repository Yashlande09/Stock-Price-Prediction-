from sklearn.metrics import mean_absolute_error, r2_score
import numpy as np

def evaluate_model(model, X_test, y_test):
    pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, pred)
    rmse = np.sqrt(((y_test - pred) ** 2).mean())
    r2 = r2_score(y_test, pred)

    return mae, rmse, r2