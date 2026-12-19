import numpy as np

data = np.array([
    [2, 40],
    [3, 50],
    [4, 60],
    [5, 70],
    [6, 80]
])

# row 0 - Study hours, row 1- exam score

X=data[:,0]
y=data[:, 1]
mean_X=np.mean(X)
mean_y=np.mean(y)
X=X.reshape(-1,1)
print(X)


"""Exercise 2 — Feature scaling (Standardization)
Objective: Bring features onto comparable numerical scales."""

X = np.array([
    [20, 20000],
    [25, 35000],
    [30, 50000],
    [35, 70000],
    [40, 90000]
])

X_mean = np.mean(X, axis=0)
std=np.std(X, axis=0)

X_scaled= (X-X_mean)/std


"""Exercise 3 — Missing-value handling
Objective: Identify and replace missing values.

Real datasets frequently contain incomplete information."""

data = np.array([
    [20, 25000],
    [25, np.nan],
    [30, 50000],
    [np.nan, 70000],
    [40, 90000]
])

missing =np.isnan(data)
missing_count=np.sum(np.isnan(data), axis=0)
mean=np.nanmean(data, axis=0) #ignore missing values
rows, cols=np.where(missing)
data[rows, cols]= mean[cols]


"""Exercise 4 — Linear regression prediction and evaluation
Objective: Use NumPy to make predictions and calculate how accurate a model is.

This is one of the most important practical exercises because it connects NumPy mathematics directly to machine learning."""

X = np.array([
    [1],
    [2],
    [3],
    [4],
    [5]
])

w = np.array([10])
b = 5

y_actual = np.array([15, 25, 35, 45, 55])

#we know for linear regression is y=Xw+b, x is feature, w is weight, b is bias

y_pred=X@w+b
error=y_actual-y_pred

MAE= np.mean(np.abs(error))
MSE=np.mean(error**2)
RMSE=np.sqrt(MSE)




"""Linear Regression from Scratch"""


import numpy as np

# 1. Dataset
X = np.array([500, 700, 900, 1100, 1300, 1500, 1700],
             dtype=float)

y = np.array([25, 35, 45, 55, 65, 75, 85],
             dtype=float)

# 2. Feature scaling
X = X / 1000

# 3. Train-test split
X_train = X[:5]
y_train = y[:5]

X_test = X[5:]
y_test = y[5:]

# 4. Initialize parameters
w = 0.0
b = 0.0

learning_rate = 0.01
epochs = 10000
n = len(X_train)

# 5. Gradient descent
for epoch in range(epochs):

    # Predictions
    y_pred = w * X_train + b

    # Loss
    loss = np.mean((y_train - y_pred) ** 2)

    # Gradients
    dw = (-2/n) * np.sum(X_train * (y_train - y_pred))
    db = (-2/n) * np.sum(y_train - y_pred)

    # Update parameters
    w -= learning_rate * dw
    b -= learning_rate * db

# 6. Test predictions
y_test_pred = w * X_test + b

# 7. Evaluation
mae = np.mean(np.abs(y_test - y_test_pred))
mse = np.mean((y_test - y_test_pred) ** 2)
rmse = np.sqrt(mse)

# 8. New prediction
new_house = np.array([1.2])
new_prediction = w * new_house + b

print("Weight:", w)
print("Bias:", b)

print("Actual:", y_test)
print("Predicted:", y_test_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

print("1200 sq ft house price:", new_prediction[0], "lakhs")
