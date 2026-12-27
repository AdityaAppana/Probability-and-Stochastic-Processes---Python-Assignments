import sys
import numpy as np
import random
import math
import matplotlib.pyplot as plt

# Initialize parameters
p = 0      # Probability parameter for Geometric distribution
lam = 0    # Rate parameter for Exponential distribution


mode = int(sys.argv[1])
filename = sys.argv[2]

# Parse distribution-specific parameter
if (mode == 0):
    p = float(sys.argv[3])      # Probability of success for Geometric
elif(mode == 1):
    lam = float(sys.argv[3])    # Rate parameter for Exponential

# ============================================================================
# Read uniform random samples from input file
# ============================================================================
file = open(f"{filename}", "r")
lines = file.readlines()

arr = []
for i in range(1, len(lines)):  # Skip header line
    arr.append(float(lines[i]))


# ============================================================================
# Mode 0: Geometric Distribution
# ============================================================================
if(mode == 0):
    csv_name = f"invsampling_mode0_{str(p).replace('.', 'p')}_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    samples = []
    
    new = open(csv_name, "a")
    for u in arr:
        k = 1
        while True:
            # Check if u falls in the k-th interval of the CDF
            if u > 1 - (1 - p)**k:
                k += 1
            else:
                new.write(f"{k}\n")
                samples.append(k)
                break
    new.close()
    
    # Count samples and compute mean
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")
    
    if samples:
        mean_val = np.mean(samples)
        with open(txt_name, "a") as txt:
            txt.write(f"Mode 0 sample mean: {mean_val}\n")


# ============================================================================
# Mode 1: Exponential Distribution
# ============================================================================
if(mode == 1):
    csv_name = f"invsampling_mode1_{str(lam).replace('.', 'p')}_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    
    new = open(csv_name, "a")
    for u in arr:
        try:
            # Apply inverse CDF: x = -ln(1-u) / λ
            val = -math.log(1 - u) / lam
            new.write(f"{val}\n")
        except(ValueError):
            # Handle edge case (shouldn't occur for valid u in (0,1))
            new.write("\n")
    new.close()

    array = []
    with open(csv_name, "r") as new:
        lines = new.readlines()
        for line in lines:
            try:
                array.append(float(line.strip()))
            except(ValueError):
                continue
    
    N = len(array)
    bins = int(np.sqrt(N)) if N > 0 else 1
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    plt.hist(array, bins=bins, edgecolor='black', alpha=0.7)
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 1")
    hist_name = f"invsampling_mode1_hist_{str(lam).replace('.', 'p')}_ee25btech11004.png"
    plt.savefig(hist_name)
    plt.close(fig)
    
    # Count samples
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")


# ============================================================================
# Mode 2: Custom Piecewise Distribution
# ============================================================================
if(mode == 2):
    csv_name = f"invsampling_mode2_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    samples = []
    
    new = open(csv_name, "a")
    for u in arr:
        if(0.33 < u < 0.67):
            # Discrete point: X = 2 with probability 0.34
            new.write("2\n")
            samples.append(2)
        elif(u <= 0.33):
            # First continuous region: X = sqrt(3u) for u in [0, 0.33]
            val = math.sqrt(3 * u)
            new.write(f"{val}\n")
            samples.append(val)
        else:
            # Second continuous region: X = 6u - 2 for u in [0.67, 1]
            val = 6 * u - 2
            new.write(f"{val}\n")
            samples.append(val)
    new.close()
    
    # Count samples
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")
    
    # Count how many times value 2 appears (should be ~34% of samples)
    count_2 = samples.count(2)
    with open(txt_name, "a") as txt:
        txt.write(f"Mode 2 count of 2: {count_2}\n")
    
    N = len(samples)
    bins = int(np.sqrt(N)) if N > 0 else 1
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    plt.hist(samples, bins=bins, edgecolor='black', alpha=0.7)
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 2")
    hist_name = f"invsampling_mode2_hist_ee25btech11004.png"
    plt.savefig(hist_name)
    plt.close(fig)

# Close input file
file.close()