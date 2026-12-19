import numpy as np

X = np.array([
    [500, 1],
    [700, 2],
    [900, 2],
    [1100, 3],
    [1300, 3],
    [1500, 4],
    [1700, 4]
], dtype=float)

y = np.array([25, 35, 45, 55, 65, 75, 85], dtype=float)

print(X.shape)
print(y.shape)

#train_test_split
X_train = X[:5]
X_test = X[5:]

y_train = y[:5]
y_test = y[5:]

mean=X_train.mean(axis=0)
std=X_train.std(axis=0)
X_train=(X_train-mean)/std
X_test=(X_test-mean)/std

print("Training data:\n", X_train)
print("Training target:\n", y_train)
print("Mean:", mean)
print("Standard deviation:", std)

w = np.zeros(2)
b = 0.0

learning_rate = 0.01
epochs = 1000
n = len(X_train)

for epoch in range(epochs):

    # Predictions
    y_pred = X_train @ w + b

    # Loss
    loss = np.mean((y_train - y_pred) ** 2)

    # Gradients
    dw = (-2/n) * (X_train.T @ (y_train - y_pred))
    db = (-2/n) * np.sum(y_train - y_pred)

    # Update parameters
    w -= learning_rate * dw
    b -= learning_rate * db

    # Display progress
    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss: {loss:.4f}")

y_pred = X_test @ w + b

print("Actual prices:", y_test)
print("Predicted prices:", y_pred)

mae = np.mean(np.abs(y_test - y_pred))
mse = np.mean((y_test - y_pred) ** 2)
rmse = np.sqrt(mse)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

new_house = np.array([[1200, 3]], dtype=float)

new_house_scaled = (new_house - mean) / std

predicted_price = new_house_scaled @ w + b

print("Predicted price:", predicted_price[0], "lakh")