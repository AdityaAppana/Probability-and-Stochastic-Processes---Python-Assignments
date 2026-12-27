import numpy as np
import matplotlib.pyplot as plt

k,n,p_1,p_2 = 40,60,0.6,0.4

for i in range(int(5)):
    wealth = k
    X = []
    X.append(40)
    count = 1
    while(wealth!=n and wealth!=0):
        gain = np.random.choice([1, 2])
        prob_of_choice = 0
        if (gain == 1):
            prob_of_choice = 0.6
        else: prob_of_choice = 0.4

        wealth = min(wealth + np.random.choice([gain,-gain], p=[prob_of_choice, 1-prob_of_choice]), n)
        X.append(wealth)
        count+=1


    npX = np.array(X)
    plt.scatter(count,X[count-1], label=f'Stopping time is {count - 1}')
    plt.plot(np.arange(1,count+1), npX, label=f'Path {i}')

plt.grid()
plt.legend()
plt.show()
