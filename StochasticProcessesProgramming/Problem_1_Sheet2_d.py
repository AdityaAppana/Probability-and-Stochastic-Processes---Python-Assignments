import numpy as np

# 1. Setup
TPM = np.array([[0.7, 0.2, 0.1],
                [0.3, 0.4, 0.3],
                [0.2, 0.3, 0.5]])

Identity = np.eye(3)
matrix = TPM.transpose() - Identity
matrix[2] = [1, 1, 1]
vector = np.array([0, 0, 1])

# Calculate theoretical answer and flatten to 1D array
answer = np.linalg.solve(matrix, vector).flatten() 

# 2. Iterate to find n
pi_n = np.array([1.0, 0.0, 0.0]) # Day 1 probabilities
n = 1
error = 1.0

# Calculate exact probabilities day by day
while error >= 1e-10:
    n += 1
    # Multiply previous day's exact probability by TPM
    pi_n = np.matmul(pi_n, TPM) 
    
    # Compare exact day n probability to theoretical answer
    error = np.linalg.norm(pi_n - answer)

print(f"Convergence reached on day n = {n}")
print(f"Final exact probabilities: {pi_n}")


