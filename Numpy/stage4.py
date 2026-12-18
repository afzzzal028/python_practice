#application of numpy in ml
import numpy as np
data = np.array([
    [1000, 2, 3000000],
    [1200, 3, 4000000],
    [1500, 3, 5000000],
    [1800, 4, 6500000]
])

X= data[:,0]

y= data[:, 1]
print(X)


data = np.array([
    [18, 45000, 1],
    [22, 55000, 2],
    [25, 65000, 3],
    [30, 80000, 4],
    [35, 95000, 5]
])

firsrt=data[:3]
print(firsrt)
salary=data[:,1]
print(salary)

x=data[:,0,1]

y= data[:,2]

new_y=y.reshape(-1,2)
