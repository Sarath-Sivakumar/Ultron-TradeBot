import pandas as pd
import numpy as np
import commons as commons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from keras.models import Sequential
from keras.layers import Dense, LSTM, Dropout

class Model:

    @staticmethod
    def calculate_RSI(close_prices, window=14):
        # Convert to numpy array
        close_prices = np.array(close_prices)

        # Calculate daily price changes
        delta = np.diff(close_prices, axis=0)

        # Separate gains (positive changes) and losses (negative changes)
        gains = delta[delta > 0]
        losses = -delta[delta < 0]

        # Ensure that gains and losses have the same length
        length_diff = len(gains) - len(losses)
        if length_diff > 0:
            losses = np.append(losses, np.zeros(length_diff))
        elif length_diff < 0:
            gains = np.append(gains, np.zeros(-length_diff))

        # Calculate average gains and losses over the specified window
        avg_gain = np.mean(gains[:window], axis=0)
        avg_loss = np.mean(losses[:window], axis=0)

        # Calculate RSI for subsequent days
        rsi_values = []

        for i in range(window, len(close_prices)):
            gain = gains[i - window] if delta[i - 1] > 0 else 0
            loss = -losses[i - window] if delta[i - 1] < 0 else 0

            avg_gain = (avg_gain * (window - 1) + gain) / window
            avg_loss = (avg_loss * (window - 1) + loss) / window

            # Avoid division by zero
            if np.any(avg_loss == 0):
                rsi = 100
            else:
                rs = avg_gain / avg_loss
                rsi = 100 - (100 / (1 + rs))

            rsi_values.append(rsi)

        return np.array(rsi_values)

    def __init__(self):
        self.open = 'Open'
        self.close = 'Close'
        self.high = 'High'
        self.low = 'Low'
        self.rsi = 'RSI'
        self.sma = 'SMA'
        self.ema = 'EMA'
        self.priceUp = 'Price_Up'
        print("Model init complete.")


    def train(self):
        # Replace with market data
        np.random.seed(42)
        date_rng = pd.date_range(start='2022-01-01', end='2022-01-31', freq='B')
        ohlc_data = pd.DataFrame(index=date_rng)

        ohlc_data[self.open] = np.random.rand(len(date_rng))
        ohlc_data[self.high] = ohlc_data[self.open] + np.random.rand(len(date_rng)) * 0.1
        ohlc_data[self.low] = ohlc_data[self.open] - np.random.rand(len(date_rng)) * 0.1
        # Generate random data for 'Close'
        ohlc_data[self.close] = np.random.rand(len(date_rng) + 14) * 10

        # Adjust the length of 'Close', 'SMA', and 'EMA'
        ohlc_data[self.close] = ohlc_data[self.close][:-14]
        ohlc_data[self.sma] = ohlc_data[self.close].rolling(window=5).mean()
        ohlc_data[self.ema] = ohlc_data[self.close].ewm(span=5, adjust=False).mean()

        # Now, calculate RSI using the adjusted 'Close'
        ohlc_data[self.rsi] = self.calculate_RSI(ohlc_data[self.close]) 

        # Create binary target variable: Price_Up
        ohlc_data[self.priceUp] = (ohlc_data[self.close] - ohlc_data[self.open]) > 0

        # Features and target variable
        X = ohlc_data[[self.open, self.high, self.low, self.close, self.sma, self.ema, self.rsi]].values[:-14]
        y = ohlc_data[self.priceUp].values[:-14]

        # Data preprocessing
        scaler = MinMaxScaler(feature_range=(0, 1))
        X = scaler.fit_transform(X)

        # Split data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Reshape input data for LSTM model
        X_train = X_train.reshape(X_train.shape[0], 1, X_train.shape[1])
        X_test = X_test.reshape(X_test.shape[0], 1, X_test.shape[1])

        # Create and compile the LSTM model
        model = Sequential()
        model.add(LSTM(50, input_shape=(X_train.shape[1], X_train.shape[2]), return_sequences=True))
        model.add(Dropout(0.2))
        model.add(LSTM(50, return_sequences=True))
        model.add(Dropout(0.2))
        model.add(LSTM(50))
        model.add(Dropout(0.2))
        model.add(Dense(1, activation='sigmoid'))
        model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])

        # Train the model
        bot = model.fit(X_train, y_train, epochs=10, batch_size=32, validation_data=(X_test, y_test))

        # Saving model to load later
        model.save("Stocky.h5", bot)
        print("Training Complete..")
        # Evaluate the model's performance
        loss, accuracy = model.evaluate(X_test, y_test)
        print(f"Model Loss: {loss}")
        print(f"Model Accuracy: {accuracy}")

m = Model()
m.train()