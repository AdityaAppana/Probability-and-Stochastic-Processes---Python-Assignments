# Import required libraries for numerical computation, plotting, and random sampling
import numpy as np
import matplotlib.pyplot as plt
import random
import sys


# Command line arguments:
#   mode - selects the method for generating random chords:
#          0: Random angle method
#          1: Random radius method  
#          2: Random endpoint method
#   N    - number of random chords to generate
mode = int(sys.argv[1])
N = int(sys.argv[2])

# Set random seed for reproducibility
np.random.seed(42)

# ============================================================================
# Mode 0: Random Angle Method

# ============================================================================
if(mode == 0):
    counter = 0  # Count of chords longer than √3
    arr = []     # Store all chord lengths
    
    for i in range(N):
        # Choose random angle uniformly from [0, π]
        angle = np.random.uniform(0, np.pi)
        # Calculate chord length using geometry: chord = 2 * sin(angle)
        chordlength = 2 * np.sin(angle)
        arr.append(chordlength)
        
        # Check if chord is longer than side of inscribed equilateral triangle
        if(chordlength > np.sqrt(3)):
            counter += 1

    # Create histogram of chord lengths
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 0)")
    plt.savefig(f'chord_hist_mode0_N{N}.png')
    plt.close(fig)


# ============================================================================
# Mode 1: Random Radius Method

# ============================================================================
if(mode == 1):
    counter = 0
    arr = []
    for i in range(N):
        # Choose random distance from center uniformly from [0, 1]
        dist = np.random.uniform(0, 1)
        # Calculate chord length: chord = 2 * sqrt(1 - d²)
        chordlength = 2 * np.sqrt(1 - dist**2)
        arr.append(chordlength)
        
        if(chordlength > np.sqrt(3)):
            counter += 1

    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 1)")
    plt.savefig(f'chord_hist_mode1_N{N}.png')
    plt.close(fig)


# ============================================================================
# Mode 2: Random Endpoint Method

# ============================================================================
if(mode == 2):
    counter = 0
    arr = []
    for i in range(N):
        # Generate uniform random variable and apply transformation
        # This gives the correct distribution for random endpoints
        uni = np.random.uniform(0, 1)
        dist = np.sqrt(uni)  # Transform to get proper distribution
        chordlength = 2 * np.sqrt(1 - dist**2)
        arr.append(chordlength)
        
        if(chordlength > np.sqrt(3)):
            counter += 1

    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    print("Fraction of chords greater than √3 is", counter/N)
    plt.hist(arr, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Chord Length")
    plt.ylabel("Number of Samples")
    plt.title("Chord Length Histogram (Mode 2)")
    plt.savefig(f'chord_hist_mode2_N{N}.png')
    plt.close(fig)