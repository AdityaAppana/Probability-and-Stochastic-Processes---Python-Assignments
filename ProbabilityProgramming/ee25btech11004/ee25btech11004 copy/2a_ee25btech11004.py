import sys
import numpy as np
import random
import math
import matplotlib.pyplot as plt

p=0
lam = 0

mode = int(sys.argv[1])
filename= sys.argv[2]
if (mode == 0):
    p = float(sys.argv[3])
elif(mode == 1):
    lam = float(sys.argv[3])


file = open (f"{filename}", "r")
lines = file.readlines()

arr=[]
for i in range(1, len(lines)):
    arr.append(float(lines[i]))



if(mode == 0):
    csv_name = f"invsampling_mode0_{str(p).replace('.', 'p')}_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    samples = []
    new = open(csv_name, "a")
    for u in arr:
        k = 1
        while True:
            if u > 1 - (1 - p)**k:
                k += 1
            else:
                new.write(f"{k}\n")
                samples.append(k)
                break
    new.close()
    # Count samples in CSV file
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")
    # Compute sample mean and append to output text file
    if samples:
        mean_val = np.mean(samples)
        with open(txt_name, "a") as txt:
            txt.write(f"Mode 0 sample mean: {mean_val}\n")


if(mode == 1):
    csv_name = f"invsampling_mode1_{str(lam).replace('.', 'p')}_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    new = open(csv_name, "a")
    for u in arr:
        try:
            val= -math.log(1-u)/lam
            new.write(f"{val}\n")
        except(ValueError):
            new.write("\n")
    new.close()  

    array=[]
    with open (csv_name, "r") as new:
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
    # Save with required format
    hist_name = f"invsampling_mode1_hist_{str(lam).replace('.', 'p')}_ee25btech11004.png"
    plt.savefig(hist_name)
    plt.close(fig)
    # Count samples in CSV file
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")


if(mode == 2):
    csv_name = f"invsampling_mode2_ee25btech11004.csv"
    txt_name = f"invsampling-out_ee25btech11004.txt"
    samples = []
    new = open(csv_name, "a")
    for u in arr:
        if(0.33<u<0.67):
            new.write("2\n")
            samples.append(2)
        elif(u<=0.33):
            val = math.sqrt(3*u)
            new.write(f"{val}\n")
            samples.append(val)
        else:
            val = 6*u - 2
            new.write(f"{val}\n")
            samples.append(val)
    new.close()
    # Count samples in CSV file
    with open(csv_name, "r") as f:
        sample_count = len(f.readlines())
    print(f"Number of samples in {csv_name}: {sample_count}")
    # (1) Print number of times 2 appears in samples (append to output file)
    count_2 = samples.count(2)
    with open(txt_name, "a") as txt:
        txt.write(f"Mode 2 count of 2: {count_2}\n")
    # (2) Plot histogram of samples with bin size sqrt(N)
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

file.close()