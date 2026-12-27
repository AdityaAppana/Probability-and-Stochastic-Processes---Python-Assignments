import numpy as np

states = np.array([0,1,2,3])

TPM = np.array([[0.5,0.5,0,0],
                [0.2,0.5,0.3,0],
                [0,0.3,0.4,0.3],
                [0.1,0,0.4,0.5]])


A = (TPM-np.eye(4)).transpose()
A[-1,:] = np.ones(4)
b = np.zeros(4)
b[3] = 1
newpi_linear_system = np.linalg.solve(A , b)
print(1/newpi_linear_system[1])


