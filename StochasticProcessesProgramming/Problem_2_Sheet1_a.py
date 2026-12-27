import numpy as np
import matplotlib.pyplot as plt

k,n,p = 40,60,0.5

fig = plt.figure()

for i in range(5):
    init = k
    X = []
    X.append(40)
    count = 1
    wins = 0;
    while(init!=0 and init!=n):
        result = np.random.choice([1,-1], p=[0.5,0.5])
        init += result
        X.append(init)
        count+=1

    if (init == n):
        wins += 1

    npX = np.array(X)
    plt.scatter(count,X[count-1], label=f'Stopping time is {count - 1}')
    plt.plot(np.arange(1,count+1), npX, label=f'Path {i}')

plt.grid()
plt.legend()
plt.show()