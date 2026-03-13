def preprocess_data(data):
    data = data[['Close']]
    data['Prediction'] = data['Close'].shift(-10)
    data.dropna(inplace=True)

    X = data[['Close']]
    y = data['Prediction']

    return X, y