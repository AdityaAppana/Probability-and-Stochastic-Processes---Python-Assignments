import random
import matplotlib.pyplot as plt

# Parameters
k, n = 40, 60
target_samples = 100

wins = []
losses = []

# Collect exactly 100 winning runs and 100 losing runs
while len(wins) < target_samples or len(losses) < target_samples:
    init = k
    steps = 0

    while 0 < init < n:
        # Standard random choice is faster for scalar operations
        init += 1 if random.random() < 0.5 else -1
        steps += 1

    if init == n:
        if len(wins) < target_samples:
            wins.append(steps)
    else:
        if len(losses) < target_samples:
            losses.append(steps)

# Plotting stopping times
plt.figure(figsize=(10, 5))
plt.plot(range(1, target_samples + 1), wins, label='Wins (Target = 60)', color='blue')
plt.plot(range(1, target_samples + 1), losses, label='Losses (Ruined = 0)', color='red')
plt.grid(True)
plt.legend()
plt.xlabel('Iteration Number')
plt.ylabel('Stopping Time (Steps)')
plt.title('Gambler\'s Ruin: Stopping Times for Wins vs. Losses')
plt.show()