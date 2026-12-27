import numpy as np
import scipy as sp
import sys
import matplotlib.pyplot as plt
import random

S = int(sys.argv[1])
p = float(sys.argv[2])
U = int(sys.argv[3])
N = int(sys.argv[4])

#Part1 : Running the experiment N times and finding the sample of mean of the experiment
random.seed(42)
values = [1,-1]
probabilities = [p, 1-p]
array = []
winarray=[]
lossarray=[]
file = open("data.txt", "a")
win = 0
loss = 0
for i in range(N):

    counter = 0
    
    updatedS = S
    while(True):
        updatedS += random.choices([1, -1], probabilities, k=1)[0]
        counter = counter +1
        if(updatedS == U):
            file.write(f"{str(counter)}\n")
            array.append(counter)
            winarray.append(counter)
            win +=1
            break
        elif(updatedS==0):
            file.write(f"{str(counter)}\n")
            array.append(counter)
            lossarray.append(counter)
            loss +=1
            break
        

#Part2 : Calculating the Expected number of games played by solving system of equations

B = np.ones(U-1)
A = np.zeros((U-1, U-1))

A[0,0] = 1
A[0,1] = -p
A[U-2, U-3] = -(1-p)
A[U-2, U-2] = 1
 
for i in range(1, U-2):
    A[i,i] = 1
    A[i, i-1] = -(1-p)
    A[i, i+1] = -p

Expectations = np.linalg.solve(A,B)

#Part3 : Calculating the probability of winning by solving system of equations

P = np.zeros(U-1)
P[U-2] = p

Probabilities = np.linalg.solve(A,P)

#Outputs

print("Sample mean", sum(array)/N)

print("Expected number of games", Expectations[S-1])

print("Probability that the gambler wins", Probabilities[S-1])

print("Fraction of times that the gambler wins", win/(win+loss))

print("Sample mean of number of games given that the gambler wins", sum(winarray)/win)

print("Sample mean of number of games given that the gambler loses", sum(lossarray)/loss)