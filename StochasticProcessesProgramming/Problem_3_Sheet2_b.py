import numpy as np

states = np.array([0,1,2,3])

TPM = np.array([[0.5,0.5,0,0],
                [0.2,0.5,0.3,0],
                [0,0.3,0.4,0.3],
                [0.1,0,0.4,0.5]])

initial = np.array([1, 0, 0, 0])
state = 0
times_for_two = []
for i in range (int(1e6)):
    prob_vec = TPM[state]
    state = np.random.choice(states, p = prob_vec)
    if(state == 1):
        times_for_two.append(i)

mean = (times_for_two[-1] - times_for_two[0])/len(times_for_two)
print(mean)