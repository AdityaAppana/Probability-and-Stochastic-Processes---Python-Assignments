import numpy as np
import matplotlib.pyplot as plt

matrix = np.array([np.zeros(50), np.zeros(50), np.zeros(50), np.zeros(50), np.zeros(50)])
times = np.arange(0, 50)
plt.figure(figsize=(10, 6))

for i in range(5):
    for j in range(50):
        theta = np.random.uniform(0, 2*np.pi)
        matrix[i][j] = np.cos(2*np.pi*j + theta)

    plt.plot(times, matrix[i], label=f'Process {i+1}')



plt.grid(True)
plt.legend()
plt.xlabel('Time')
plt.ylabel('Value')
plt.show()