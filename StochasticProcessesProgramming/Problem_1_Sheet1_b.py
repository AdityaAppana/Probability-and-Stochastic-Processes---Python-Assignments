import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(10,6))
n = 50
times = np.arange(0,n)
instances = 50
array = np.zeros((instances,n))

for i in range(n):
    for j in range(n):
        array[i][j] = np.random.normal(0,1)
    plt.scatter(times,array[i])

plt.xlabel(f"Time ({n} instances)")
plt.ylabel("Value")
plt.show()

