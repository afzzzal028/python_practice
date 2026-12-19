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

x=data[:,0]

y= data[:,2]

new_y=y.reshape(-1,1)

arr= [1,2,3,4,5]

squared=[]

for i in arr:
    squared.append(i**2)

print(squared)


import numpy as np

X = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

# 1. Add 5 to every element
new=X+5
# 2. Multiply every element by 2
new_1=X*2
# 3. Calculate the mean of each column
mean=np.mean(X, axis=0)
# 4. Calculate the mean of each row
mean_row=np.mean(X, )
# 5. Subtract column means from X
X_normmalised= X-mean
# 6. Create weights
w = np.array([2, 3])

# 7. Perform matrix multiplication X @ w
multipliaction=X@w
# 8. Calculate standard deviation of X

np.where() #a condtional statement with if else in it np.where(condition, value_if_true, value_if_false)