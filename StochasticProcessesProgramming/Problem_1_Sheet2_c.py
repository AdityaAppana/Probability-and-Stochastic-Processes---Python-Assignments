import numpy as np
import matplotlib.pyplot as plt

TPM = np.array([[0.7, 0.2, 0.1],
                [0.3, 0.4, 0.3],
                [0.2, 0.3, 0.5]])

Identity = np.eye(3)
matrix = TPM.transpose() - Identity
matrix[2] = [1,1,1]

vector = np.array([[0],
                  [0],
                  [1]])

answer = np.linalg.solve(matrix, vector)
print(answer)

