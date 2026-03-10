# 📈 Stock Price Prediction using Machine Learning

A complete **End-to-End Machine Learning Web Application** that predicts
future stock prices using **Random Forest Regressor** and **Linear
Regression** models. The system fetches real historical stock data,
trains ML models, evaluates performance, and provides predictions
through a **Flask web interface**.

------------------------------------------------------------------------

# 🚀 Features

-   Fetch real-time stock data using **yfinance API**
-   Data preprocessing and feature engineering
-   Train **Linear Regression** and **Random Forest** models
-   Compare model performance using **MAE, RMSE, and R² score**
-   Predict future stock prices
-   Visualize stock price trends
-   User-friendly **web interface using Flask**

------------------------------------------------------------------------

# 🧠 Machine Learning Models

## Linear Regression

A statistical model used to understand the relationship between stock
prices and time.

## Random Forest Regressor

An ensemble learning algorithm that improves prediction accuracy by
combining multiple decision trees.

------------------------------------------------------------------------

# 🏗️ Project Architecture

User (Browser) ↓ Frontend (HTML + Bootstrap) ↓ Flask Backend API ↓ Data
Collection (yfinance) ↓ Data Preprocessing ↓ Model Training ↓ Model
Evaluation ↓ Prediction Engine ↓ Result Dashboard

------------------------------------------------------------------------

# 📂 Project Structure

stock-price-prediction-ml

├── app.py ├── requirements.txt ├── README.md

├── models │ ├── train_model.py │ ├── predict.py │ └── saved_models

├── utils │ ├── data_loader.py │ ├── preprocessing.py │ └──
evaluation.py

├── templates │ ├── index.html │ └── result.html

├── static │ ├── css │ └── images

└── data

------------------------------------------------------------------------

# ⚙️ Installation

Clone the repository

git clone https://github.com/yourusername/stock-price-prediction-ml.git

Navigate to the project directory

cd stock-price-prediction-ml

Install dependencies

pip install -r requirements.txt

Run the application

python app.py

Open browser

http://127.0.0.1:5000

------------------------------------------------------------------------

# 📊 Model Evaluation Metrics

  Metric     Description
  ---------- -------------------------
  MAE        Mean Absolute Error
  RMSE       Root Mean Squared Error
  R² Score   Model Accuracy Score

------------------------------------------------------------------------

# 💻 Tech Stack

  Technology     Purpose
  -------------- ----------------------
  Python         Programming Language
  Flask          Backend Framework
  Scikit-learn   Machine Learning
  Pandas         Data Processing
  Matplotlib     Data Visualization
  yfinance       Stock Data API
  HTML/CSS       Frontend

------------------------------------------------------------------------

# 📌 Future Improvements

-   Add **LSTM Deep Learning model**
-   Real-time stock price dashboard
-   Interactive charts using **Plotly**
-   Deploy on **AWS / Render**
-   Add **multiple stock comparison**

------------------------------------------------------------------------

# 👨‍💻 Author

**Yash Lande**\
Computer Science Engineer\
Machine Learning & Backend Development

GitHub: https://github.com/Yashlande09

------------------------------------------------------------------------

⭐ If you like this project, please star the repository.
