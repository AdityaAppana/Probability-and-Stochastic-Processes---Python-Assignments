import numpy as np
np.random.seed(42)
TPM = np.array([[0.5,0.5,0,0],
                [0.2,0.5,0.3,0],
                [0,0.3,0.4,0.3],
                [0.1,0,0.4,0.5]])

states = np.array([0,1,2,3])
initial= np.array([1,0,0,0])

current_state = 0
times = np.zeros(int(1e5))


for i in range (int(1e5)):
    counter = 0
    current_state = 0
    while(current_state != 3):
        counter+=1
        current_prob = TPM[current_state]
        current_state = np.random.choice(states, p=current_prob)
        
    times[i] = counter

mean = np.sum(times)/ np.size(times)
print(mean)

