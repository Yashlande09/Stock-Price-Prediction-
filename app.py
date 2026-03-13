from flask import Flask, render_template, request
from utils.data_loader import fetch_stock_data
from utils.preprocessing import preprocess_data
from models.train_model import train_models
from utils.evaluation import evaluate_model
from models.predict import predict_price

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    if request.method == "POST":
        ticker = request.form["ticker"]

        data = fetch_stock_data(ticker)

        X, y = preprocess_data(data)

        lr, rf, X_test, y_test = train_models(X, y)

        mae, rmse, r2 = evaluate_model(rf, X_test, y_test)

        prediction = predict_price(X.iloc[-1][0])

        return render_template(
            "result.html",
            prediction=prediction,
            mae=mae,
            rmse=rmse,
            r2=r2
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)