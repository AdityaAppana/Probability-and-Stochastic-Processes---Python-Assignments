import numpy as np
import matplotlib.pyplot as plt

TPM = np.array([[0, 0.5, 0.5, 0, 0, 0],
                [0, 0, 0.5, 0.5, 0, 0],
                [0.5, 0, 0, 0, 0.5, 0],
                [0, 0.5, 0, 0, 0, 0.5],
                [0, 0, 0.5, 0, 0, 0.5],
                [0.5, 0, 0, 0, 0.5, 0]])
alpha = 0.85
ones = np.array([np.ones(6), np.ones(6), np.ones(6), np.ones(6), np.ones(6), np.ones(6)])

G = alpha*TPM + ((1-alpha)*ones)/6

pi = np.ones(6)/6

counter = 0
newpi = np.linalg.matmul(pi, G)

while(np.linalg.norm(pi - newpi)> 1e-6 and counter<1e4):
     pi = newpi
     newpi = np.linalg.matmul(pi, G)
     counter+=1

print(newpi)
A = (G-np.eye(6)).transpose()
A[-1,:] = np.ones(6)
b = np.zeros(6)
b[5] = 1
newpi_linear_system = np.linalg.solve(A , b)
print(newpi_linear_system)