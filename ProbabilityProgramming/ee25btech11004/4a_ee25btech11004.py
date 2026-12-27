# Import required libraries for numerical computation, plotting, and mathematical functions
import numpy as np
import matplotlib.pyplot as plt
import sys
import math

# Set random seed for reproducibility
np.random.seed(42)


# Number of experiments (samples to generate)
N = int(sys.argv[1])

# ============================================================================
# Step 1: Generate N samples, each containing 10 uniform random variables
# ============================================================================
matrix = np.zeros((N, 10))
for i in range(N):
    # Generate 10 uniform random variables in [0, 1] for each experiment
    matrix[i] = np.random.uniform(0, 1, size=10)

# ============================================================================
# Step 2: Sort each sample to obtain order statistics
# ============================================================================
for i in range(N):
    matrix[i] = np.sort(matrix[i])

# ============================================================================
# Step 3: Plot histogram of the 4th order statistic (index 3)

# ============================================================================
fig = plt.figure(figsize = (6,6))
ax = fig.add_subplot(111)
bin_width = 0.01  # Desired bin width for histogram
bins = np.arange(matrix[:,3].min(), matrix[:,3].max() + bin_width, bin_width)

# Create histogram with density=True to normalize to PDF
plt.hist(matrix[:,3], bins=bins, density=True, edgecolor='black', alpha=0.7)

# ============================================================================
# Step 4: Overlay theoretical Beta distributions

# For 4th order statistic (k=4, n=10): Beta(4, 7)
# For 5th order statistic (k=5, n=10): Beta(5, 6)
# ============================================================================
xval = np.arange(0, 1, 0.0001)

# Theoretical PDF for 4th order statistic: Beta(4, 7)
# Using formula: n! / ((k-1)! (n-k)!) * x^(k-1) * (1-x)^(n-k)
yvala = math.factorial(10) * (xval**3) * ((1-xval)**6) / (math.factorial(3) * math.factorial(6))

# Theoretical PDF for 5th order statistic: Beta(5, 6)
yvalb = math.factorial(10) * (xval**4) * ((1-xval)**5) / (math.factorial(4) * math.factorial(5))

# Plot both theoretical curves
plt.plot(xval, yvala, 'r-', linewidth=2, label=r'$f_a$')
plt.plot(xval, yvalb, 'b-', linewidth=2, label=r'$f_b$')

plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()
plt.title("Mode 1")
plt.show()

# Print identifier
print("a")