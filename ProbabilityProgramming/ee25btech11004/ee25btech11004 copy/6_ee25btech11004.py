import numpy as np
import matplotlib.pyplot as plt
import sys
import random

np.random.seed(42)

mode = int(sys.argv[1])
n = int(sys.argv[2])
N = int(sys.argv[3])

if (mode == 0):
    p = float(sys.argv[4])
    matrix = np.zeros((N, n))
    averages = np.zeros((N))

    for i in range(N):
        matrix[i] = np.random.binomial(n=1, p=p, size=n)
        averages[i] = np.average(matrix[i])
        
    # Corrected: Using Theoretical Mean and Variance
    theoretical_mean = p
    # Variance of Bernoulli is p*(1-p). CLT variance is p*(1-p)/n
    theoretical_stdtotal = np.sqrt((p * (1 - p)) / n)

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111)
    
    # Create histogram (using density=True so it naturally scales with the PDF)
    counts, bins, patches = plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    
    # Create normal distribution curve
    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (theoretical_stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - theoretical_mean) / theoretical_stdtotal) ** 2)
    
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={theoretical_mean:.3f}, $\sigma$={theoretical_stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 0: Bernoulli CLT")
    plt.legend()
    plt.savefig(f'CLT_mode0_hist_ee25btech11004.png')
    plt.close(fig)


if (mode == 1):
    p = float(sys.argv[4])
    matrix = np.zeros((N, n))
    averages = np.zeros((N))

    for i in range(N):
        matrix[i] = np.random.geometric(p=p, size=n)
        averages[i] = np.average(matrix[i])
        
    # Corrected: Using Theoretical Mean and Variance
    theoretical_mean = 1 / p
    # Variance of Geometric is (1-p)/(p^2). CLT variance is ((1-p)/(p^2))/n
    theoretical_stdtotal = np.sqrt(((1 - p) / (p ** 2)) / n)

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111)
    
    # Create histogram
    counts, bins, patches = plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)

    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (theoretical_stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - theoretical_mean) / theoretical_stdtotal) ** 2)
    
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={theoretical_mean:.3f}, $\sigma$={theoretical_stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 1: Geometric CLT")
    plt.legend()
    plt.savefig(f'CLT_mode1_hist_ee25btech11004.png')
    plt.close(fig)


if (mode == 2):
    lam = float(sys.argv[4])
    matrix = np.zeros((N, n))
    averages = np.zeros((N))

    for i in range(N):
        matrix[i] = np.random.exponential(scale=lam, size=n)
        averages[i] = np.average(matrix[i])
        
    # Corrected: Using Theoretical Mean and Variance
    # Assuming 'lam' parameter correlates to scale (mean) in the numpy function
    theoretical_mean = lam
    # Variance of Exponential is lam^2. CLT variance is lam^2/n
    theoretical_stdtotal = np.sqrt((lam ** 2) / n)

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111)
    
    # Create histogram
    counts, bins, patches = plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    
    # Create normal distribution curve
    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (theoretical_stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - theoretical_mean) / theoretical_stdtotal) ** 2)
    
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={theoretical_mean:.3f}, $\sigma$={theoretical_stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 2: Exponential CLT")
    plt.legend()
    plt.savefig(f'CLT_mode2_hist_ee25btech11004.png')
    plt.close(fig)


if (mode == 3):
    p = float(sys.argv[4])
    q = float(sys.argv[5])
    matrix = np.zeros((N, n))
    averages = np.zeros((N))
    
    # Initial state: P(X_0 = 1) = p/(p+q)
    matrix[:, 0] = np.random.binomial(n=1, p=p/(p+q), size=N)
    for i in range(1, n):
        for k in range(N):
            if matrix[k][i-1] == 0:
                matrix[k][i] = np.random.binomial(n=1, p=p, size=1)[0]
            else:
                matrix[k][i] = np.random.binomial(n=1, p=1-q, size=1)[0]
    for i in range(N):
        averages[i] = np.average(matrix[i])

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111)
    counts, bins, patches = plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 3: Correlated Samples CLT")
    plt.savefig(f'CLT_mode3_hist_ee25btech11004.png')
    plt.close(fig)