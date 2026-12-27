import numpy as np
import matplotlib.pyplot as plt

import time

start = time.perf_counter()  # High-resolution clock

k,n,p = 40,60,0.5
wins = 0;

for i in range(int(1e4)):
    init = k
    X = []
    X.append(40)
    count = 1
    while(init!=0 and init!=n):
        result = np.random.choice([1,-1], p=[0.5,0.5])
        init += result
        X.append(init)
        count+=1

    if (init == n):
        wins += 1


print(wins/int(1e4))

end = time.perf_counter()
print(f"Run time: {end - start} seconds")