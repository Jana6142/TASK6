import numpy as np
A = np.array([10, 20, 30, 40, 50])
B = np.array([5, 4, 3, 2, 1])
sum_AB = A + B
diff = A - B
mult = A * B
div = A / B
mean_A = A.mean()
max_A = A.max()
min_A = A.min()
dot_product = np.dot(A, B)
reshaped_A = A.reshape(5, 1)
print(A + B)
print(A - B)
print(A * B)
print(A / B)
print(A.mean())
print(A.max())
print(A.min())
print(dot_product)
print(reshaped_A)