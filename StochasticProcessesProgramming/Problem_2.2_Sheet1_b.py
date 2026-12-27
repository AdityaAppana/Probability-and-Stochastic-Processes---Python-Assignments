import numpy as np
import matplotlib.pyplot as plt
import time

start = time.perf_counter()  # High-resolution clock

k,n,p_1,p_2 = 40,60,0.6,0.4
wins = 0

for i in range(10_000):
    wealth = k

    while wealth != 0 and wealth != n:
        gain = np.random.choice([1, 2], p=[p_1, p_2])
        direction = np.random.choice(
            [1, -1],
            p=[p_1 if gain == 1 else p_2,
               p_2 if gain == 1 else p_1]
        )

        wealth = max(0, min(wealth + direction * gain, n))

    if wealth == n:
        wins += 1

print(wins/int(1e4))

end = time.perf_counter()
print(f"Run time: {end - start} seconds")
