import numpy as np
import matplotlib.pyplot as plt
import sys
import math

np.random.seed(42)

N = int(sys.argv[1])

matrix = np.zeros((N,10))
for i in range(N):
    matrix[i] = np.random.uniform(0,1, size=10)

for i in range(N):
    matrix[i] = np.sort(matrix[i])

fig = plt.figure(figsize = (6,6))
ax = fig.add_subplot(111)
bin_width = 0.01  # Desired bin width
bins = np.arange(matrix[:,3].min(), matrix[:,3].max() + bin_width, bin_width)
plt.hist(matrix[:,3], bins=bins, density=True, edgecolor='black', alpha=0.7)
xval = np.arange(0,1,0.0001)
yvala = math.factorial(10) * (xval**3) * ((1-xval)**6)/(math.factorial(3)*math.factorial(6))
yvalb = math.factorial(10) * (xval**4) * ((1-xval)**5)/(math.factorial(4)*math.factorial(5))
plt.plot(xval, yvala, 'r-', linewidth=2, label=r'$f_a$')
plt.plot(xval, yvalb, 'b-', linewidth=2, label=r'$f_b$')
plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()
plt.title("Mode 1")
plt.show()

print("a")