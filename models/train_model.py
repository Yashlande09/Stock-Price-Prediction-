from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

def train_models(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2
    )

    lr_model = LinearRegression()
    rf_model = RandomForestRegressor(n_estimators=100)

    lr_model.fit(X_train, y_train)
    rf_model.fit(X_train, y_train)

    joblib.dump(lr_model, "models/saved_models/lr_model.pkl")
    joblib.dump(rf_model, "models/saved_models/rf_model.pkl")

    return lr_model, rf_model, X_test, y_test