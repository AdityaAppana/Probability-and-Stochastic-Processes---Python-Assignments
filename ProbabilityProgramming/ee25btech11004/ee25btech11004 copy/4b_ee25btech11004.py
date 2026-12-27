import numpy as np
import matplotlib.pyplot as plt
import sys
from scipy.stats import beta

# Parse arguments
filename = sys.argv[1]
batch_size = int(sys.argv[2])

# Read data
with open(filename, 'r') as f:
    data = list(map(int, f.read().strip().split()))

m = len(data)  # number of batches

# Initial prior: Beta(1, 1) (Uniform)
alpha = 1
beta_param = 1

alphas = [alpha]
betas = [beta_param]
means = []
variances = []


# Sequential Bayesian update
for i in range(m):
    heads = data[i]
    tails = batch_size - heads
    alpha += heads
    beta_param += tails
    alphas.append(alpha)
    betas.append(beta_param)
    mean = alpha / (alpha + beta_param)
    var = (alpha * beta_param) / ((alpha + beta_param) ** 2 * (alpha + beta_param + 1))
    means.append(mean)
    variances.append(var)

# Plot PDFs for each iteration
theta = np.linspace(0, 1, 500)
plt.figure(figsize=(8, 6))
for i in range(m + 1):
    plt.plot(theta, beta.pdf(theta, alphas[i], betas[i]), label=f'Iter {i}')
plt.xlabel('θ (Coin Bias)')
plt.ylabel('PDF')
plt.title('Posterior PDF of θ after each batch')
plt.legend()
plt.savefig('bayesian_posterior_progression_ee25btech11004.png')
plt.close()

# Plot variance vs iteration
plt.figure(figsize=(8, 6))
plt.plot(range(1, m + 1), variances, marker='o')
plt.xlabel('Iteration')
plt.ylabel('Variance of θ')
plt.title('Variance of θ vs Iteration')
plt.savefig('bayesian_variance_vs_iteration_ee25btech11004.png')
plt.close()

# Print final mean and variance
final_mean = means[-1]
final_variance = variances[-1]
print(f"Final mean: {final_mean}")
print(f"Final variance: {final_variance}")