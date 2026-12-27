import numpy as np
import numpy.random 
import matplotlib.pyplot as plt

np.random.seed(42)
states = [1,2,3]

# 1 = Sunny
# 2 = Cloudy
# 3 = Rainy

TPM = np.array([[0.7, 0.2, 0.1],
                [0.3, 0.4, 0.3],
                [0.2, 0.3, 0.5]])

dim = TPM.shape[0]
pi_1 = np.array([1,0,0])

conditions = np.zeros(365)
conditions[0] = 1;
prob = pi_1


for i in range(1,365):
    # 1. Look at what the weather ACTUALLY was yesterday
    yesterday_weather_index = int(conditions[i-1]) - 1
    
    # 2. Grab only the probabilities for that specific weather
    prob = TPM[yesterday_weather_index]
    
    # 3. Roll the dice
    weather = np.random.choice(states, p=prob)
    conditions[i] = weather

print(conditions)

plot = plt.figure(figsize=(12, 7))
fig = plot.add_subplot(111)

fig.plot(np.arange(0,365), conditions, marker='o', markersize=3)
plt.xlabel('Day')
plt.ylabel('Weather State')
plt.yticks([1, 2, 3], ['Sunny', 'Cloudy', 'Rainy'])
plt.title('Simulated Weather Sample Path')
plt.grid(True)
plt.savefig('Sample_Path_Weather.png')