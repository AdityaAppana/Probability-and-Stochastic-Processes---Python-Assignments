import numpy as np
import matplotlib.pyplot as plt

TPM = np.array([[0,0.5,0.5,0,0,0],
               [0.2,0,0.8,0,0,0],
               [0,0,0,0.5,0.5,0],
               [0,0,0,0,0.4,0.6],
               [0,0,0,0.5,0,0.5],
               [0,0,0,0.3,0.7,0]])

history= np.zeros((500,10))
states = np.array([0,1,2,3,4,5])

reachability_matrix = np.zeros((6,6), dtype=int)


for i in range(500):
    init = np.random.choice(states)
    history[i][0] = init

    for j in range(1,10):
        prob = TPM[init]
        nextstate = np.random.choice(states, p=prob)
        init = nextstate
        history[i][j] = nextstate

for i in range(500):
    for j in range(10):
        for k in range(j,10):
            reachability_matrix[int(history[i,j]),int(history[i,k])] = 1


print(reachability_matrix)

C = np.zeros((6,6))
R = reachability_matrix

for i in range(6):
    for j in range(6):
        if(int(R[i][j]) & int(R[j][i])):
            C[i][j] = 1

print(C)

# checking for communicating classes
comm_classes = []
for i in range(6):
    comm = [i+1]
    for j in range(6):
        if(i!=j and C[i][j] == 1):
            comm.append(j+1)

    comm_classes.append(comm)

print(comm_classes)
print("last class : ", comm_classes[-1])
print(len(comm_classes))
finalcomm_class = []
for i in range(len(comm_classes)):
    print("I value : ", i)
    comm = comm_classes[i]
    checking = 0
    for j in range(len(comm)-1):
        if(comm[j]<=comm[j+1]):
            continue
        else:
            checking = 1
            break

    if(checking == 0):
        finalcomm_class.append(comm)
print(finalcomm_class)