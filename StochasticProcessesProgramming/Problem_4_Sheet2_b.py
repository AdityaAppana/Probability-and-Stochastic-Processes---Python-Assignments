import numpy as np
import matplotlib.pyplot as plt

TPM = np.array([[0,0.5,0.5,0,0,0],
               [0.2,0,0.8,0,0,0],
               [0,0,0,0.5,0.5,0],
               [0,0,0,0,0.4,0.6],
               [0,0,0,0.5,0,0.5],
               [0,0,0,0.3,0.7,0]])

history= np.zeros((500,100))
states = np.array([0,1,2,3,4,5])

reachability_matrix = np.zeros((6,6), dtype=int)

fii = np.zeros(6)

for k in range(6):

    for i in range(500):
        history[i][0] = k
        init = k
        for j in range(1,100):
            prob = TPM[init]
            nextstate = np.random.choice(states, p=prob)
            init = nextstate
            history[i][j] = nextstate

    sum = 0
    for i in range(500):
        for j in range(1,100):
            if(history[i][j]==k):
                sum+=1
                break
            else: continue   

    fii[k] = sum/500

for i in range(6):
    if fii[i]<1: print(f'State {i} is transient')
    else: print(f'State {i} is recurrent')

for i in range(500):
    for j in range(10):
        for k in range(j,10):
            reachability_matrix[int(history[i,j]),int(history[i,k])] = 1
print(reachability_matrix)

