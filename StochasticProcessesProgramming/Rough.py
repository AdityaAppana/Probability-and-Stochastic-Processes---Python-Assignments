import numpy as np
A = np.matrix([[0,0.5,0.5,0],
               [0.5,0,0.5,0],
               [0,0.5,0,0.5],
               [0,0,0,1]])

B = np.linalg.matrix_power(A,3)
#print(B)

C = np.linalg.matmul([1,0,0,0], B)
print(C)
