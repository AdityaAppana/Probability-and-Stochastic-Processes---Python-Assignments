import numpy as np
import scipy as sp
import sys
import matplotlib.pyplot as plt
import random


S = int(sys.argv[1])
p = float(sys.argv[2])
U = int(sys.argv[3])
N = int(sys.argv[4])

random.seed(42)
values = [1, -1]              # Win (+1) or lose (-1) $1
probabilities = [p, 1 - p]    # Corresponding probabilities
array = []                    # All termination times
winarray = []                 # Termination times for winning scenarios
lossarray = []                # Termination times for losing scenarios

file = open("data.txt", "a")  # Output file for raw data
win = 0                       # Counter for wins
loss = 0                      # Counter for losses

# Run N simulations
for i in range(N):
    counter = 0               # Games played in this simulation
    updatedS = S              # Current capital (starts at S)
    
    # Simulate until gambler reaches target U or is ruined ($0)
    while(True):
        # Play one game: win or lose $1 based on probability p
        updatedS += random.choices([1, -1], probabilities, k=1)[0]
        counter = counter + 1
        
        # Check if gambler reached target (wins)
        if(updatedS == U):
            file.write(f"{str(counter)}\n")
            array.append(counter)
            winarray.append(counter)
            win += 1
            break
        # Check if gambler is ruined (reaches $0)
        elif(updatedS == 0):
            file.write(f"{str(counter)}\n")
            array.append(counter)
            lossarray.append(counter)
            loss += 1
            break


# Create coefficient matrix A (U-1 x U-1)
B = np.ones(U-1)              # Right-hand side vector (all 1s)
A = np.zeros((U-1, U-1))

# Boundary conditions are embedded in the matrix
A[0, 0] = 1                   # E(1) equation
A[0, 1] = -p                  # -p * E(2)
A[U-2, U-3] = -(1 - p)        # -(1-p) * E(U-2)
A[U-2, U-2] = 1               # E(U-1) equation
1
for i in range(1, U - 2):
    A[i, i] = 1               # E(i) coefficient
    A[i, i - 1] = -(1 - p)    # -(1-p) * E(i-1)
    A[i, i + 1] = -p          # -p * E(i+1)

# Solve the system: A * Expectations = B
Expectations = np.linalg.solve(A, B)



# Create boundary vector P
P = np.zeros(U-1)
P[U - 2] = p                  # Boundary condition at state U-1

# Solve the system: A * Probabilities = P
Probabilities = np.linalg.solve(A, P)


# ============================================================================
# Output Results
# ============================================================================

print("Sample mean", sum(array) / N)

print("Expected number of games", Expectations[S - 1])

print("Probability that the gambler wins", Probabilities[S - 1])

print("Fraction of times that the gambler wins", win / (win + loss))

print("Sample mean of number of games given that the gambler wins", sum(winarray) / win)

print("Sample mean of number of games given that the gambler loses", sum(lossarray) / loss)