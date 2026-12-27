import numpy as np
import matplotlib.pyplot as plt

M = int(1e4)  # Realizations
N = 3         # Window size
T = 10        # Time horizon n = 1..10

# Generate Gaussian noise including padding for boundary conditions
X = np.random.normal(0, 1, size=(M, T + N - 1))

# Compute Y_n = (1/N) * sum_{i=0}^{N-1} X_{n-i}
Y = np.zeros((M, T))
for n in range(1, T + 1):
    idx = n + N - 2
    Y[:, n - 1] = np.mean(X[:, idx - N + 1 : idx + 1], axis=1)

# 1. Estimate and plot the mean process mu_Y(n)
mu_Y = np.mean(Y, axis=0)

plt.figure(figsize=(8, 4))
plt.plot(range(1, T + 1), mu_Y, 'o-', label=r'Estimated $\mu_Y(n)$')
plt.axhline(0, color='r', linestyle='--', label='Theoretical Mean (0)')
plt.xlabel('n')
plt.ylabel(r'$\mu_Y(n)$')
plt.title('Mean Process Estimate')
plt.legend()
plt.grid(True)
plt.show()

# 2. Estimate Covariance Matrix C_Y(n1, n2)
cov_matrix = (Y.T @ Y) / M
print("Estimated Covariance Matrix C_Y(n1, n2):")
print(np.round(cov_matrix, 3))