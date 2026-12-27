import sys
import numpy as np
import matplotlib.pyplot as plt

mu0 = float(sys.argv[1])
sigma0 = float(sys.argv[2])  
filename = sys.argv[3]

# First pass: count lines in file
with open(f"{filename}", 'r') as file:
    N = sum(1 for line in file if line.strip())

# Create matrix with correct size
matrix = np.zeros((N, 3))
with open(f"{filename}", 'r') as file:
    i = 0
    for line in file:
        line = line.lstrip().rstrip()
        if line:
            sample, sigmai_sq, h = float(line.split(",")[0]), float(line.split(",")[1]), float(line.split(",")[2])
            matrix[i] = [sample, sigmai_sq, h]
            i += 1

estimates = np.zeros(N)

# Iterative MMSE estimation using Bayesian updating
for i in range(N):
    numerator = 0
    denominator = 1/(sigma0**2)
    for k in range(i):
        numerator += matrix[k][2]*(matrix[k][0] - mu0*matrix[k][2])/(matrix[k][1])
        denominator += matrix[k][2]**2/matrix[k][1]
    postmean = numerator/denominator
    estimates[i] = postmean + mu0

print(N)

plt.scatter(range(N), estimates, s=5, label='MMSE Estimate', color='teal')
plt.xlabel('Sample Index')
plt.ylabel('MMSE Estimate Value')
plt.title('MMSE Estimate vs Sample Index')
plt.legend()
plt.grid()
plt.savefig('MMSE_estimate_vs_index_ee25btech11004.png')
plt.close()