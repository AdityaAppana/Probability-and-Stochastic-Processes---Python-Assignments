import numpy as np
import matplotlib.pyplot as plt
import random
import sys

mode = int(sys.argv[1])
N = int(sys.argv[2])


np.random.seed(42)
if(mode == 0):
    counter = 0
    arr=[]
    for i in range(N):
        angle = np.random.uniform(0,np.pi)
        chordlength = 2 * np.sin(angle)
        arr.append(chordlength)
        if(chordlength > np.sqrt(3)):
            counter+=1

    
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 0)")
    plt.savefig(f'chord_hist_mode0_N{N}.png')
    plt.close(fig)



if(mode == 1):
    counter = 0
    arr=[]
    for i in range(N):
        dist = np.random.uniform(0,1)
        chordlength = 2 * np.sqrt(1- dist**2)
        arr.append(chordlength)
        if(chordlength > np.sqrt(3)):
            counter+=1

    
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 1)")
    plt.savefig(f'chord_hist_mode1_N{N}.png')
    plt.close(fig)


if(mode == 2):
    counter = 0
    arr=[]
    for i in range(N):
        uni = np.random.uniform(0,1)
        dist = np.sqrt(uni)
        chordlength = 2 * np.sqrt(1- dist**2)
        arr.append(chordlength)
        if(chordlength > np.sqrt(3)):
            counter+=1

    
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 2)")
    plt.savefig(f'chord_hist_mode2_N{N}.png')
    plt.close(fig)