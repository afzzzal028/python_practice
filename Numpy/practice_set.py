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
#X=X.reshape(-1,1)
print(X)
