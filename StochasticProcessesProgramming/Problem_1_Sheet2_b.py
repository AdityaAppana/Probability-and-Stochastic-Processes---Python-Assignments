import numpy as np
import numpy.random 
import matplotlib.pyplot as plt
np.random.seed(42)
states = np.array([1,2,3])

# 1 = Sunny
# 2 = Cloudy
# 3 = Rainy

TPM = np.array([[0.7, 0.2, 0.1],
                [0.3, 0.4, 0.3],
                [0.2, 0.3, 0.5]])

dim = TPM.shape[0]
pi_1 = np.array([1,0,0])

samples = np.zeros(int(10e5))
conditions = np.zeros(25)
conditions[0] = 1
for j in range(int(10e5)):

    nextstate = np.matmul(pi_1,TPM)

    weather = np.random.choice(states, p=nextstate)
    conditions[0] = weather

    for i in range(1,25):
        # 1. Look at what the weather ACTUALLY was yesterday
        yesterday_weather_index = int(conditions[i-1]) - 1
    
        # 2. Grab only the probabilities for that specific weather
        prob = TPM[yesterday_weather_index]
    
        # 3. Roll the dice
        weather = np.random.choice(states, p=prob)
        conditions[i] = weather

    samples[j] = conditions[24]


one_count = (samples == 1).sum()
two_count = (samples == 2).sum()
three_count = (samples == 3).sum()

one_freq = one_count / int(10e5)
two_freq = two_count / int(10e5)
three_freq = three_count / int(10e5)

empirical = np.array([one_freq, two_freq, three_freq])

print(f"Empirical frequency of Sunny: {one_freq:.4f}")
print(f"Empirical frequency of Cloudy: {two_freq:.4f}")
print(f"Empirical frequency of Rainy: {three_freq:.4f}")