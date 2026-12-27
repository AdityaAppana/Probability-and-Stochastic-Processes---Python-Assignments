
import numpy as np
import matplotlib.pyplot as plt
import sys
import random

# Set random seed for reproducibility of results
np.random.seed(42)

mode = int(sys.argv[1])
n = int(sys.argv[2])
N = int(sys.argv[3])

# ============================================================================
# Mode 0: Bernoulli/Binomial Distribution
# Tests CLT with binary (0/1) random variables
# ============================================================================
if (mode ==0):
    # Probability of success for Bernoulli trials
    p = float(sys.argv[4])
    
    # matrix: stores N experiments, each with n Bernoulli samples
    matrix = np.zeros((N,n))
    # averages: stores the sample mean for each of the N experiments
    averages = np.zeros((N))
    # std: stores the standard deviation for each experiment
    std = np.zeros((N))

    # Run N experiments, each generating n Bernoulli samples
    for i in range(N):
        # Generate n Bernoulli trials with probability p
        matrix[i] = np.random.binomial(n=1, p=p, size=n)
        # Compute sample mean for this experiment
        averages[i] = np.average(matrix[i])
        # Compute sample standard deviation for this experiment
        std[i] = np.std(matrix[i])
    
    # Theoretical mean and standard deviation for Bernoulli
    # Mean: E[X] = p, Std: sqrt(p(1-p)/n)
    mean = p
    stdtotal = np.sqrt(p * (1 - p) / n)

    # Create figure for histogram visualization
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    
    # Create histogram of sample means with density=True for proper PDF scaling
    plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    
    # Create normal distribution curve to overlay on histogram
    # This demonstrates that sample means follow normal distribution (CLT)
    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / stdtotal) ** 2)
    
    # Plot the theoretical normal distribution
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={mean:.3f}, $\sigma$={stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 0")
    plt.legend()
    plt.savefig(f'CLT_mode0_hist_ee25btech11004.png')  # X = 0, 1, 2
    plt.close(fig)


# ============================================================================
# Mode 1: Geometric Distribution
# Tests CLT with geometrically distributed random variables
# ============================================================================
if (mode ==1):
    # Probability parameter for geometric distribution (probability of first success)
    p = float(sys.argv[4])
    
    matrix = np.zeros((N,n))
    averages = np.zeros((N))
    std = np.zeros((N))

    # Run N experiments, each generating n geometric samples
    for i in range(N):
        # Generate n samples from geometric distribution with parameter p
        matrix[i] = np.random.geometric(p=p, size=n)
        averages[i] = np.average(matrix[i])
        std[i] = np.std(matrix[i])
    
    # Theoretical mean and standard deviation for Geometric
    # Mean: E[X] = 1/p, Std: sqrt((1-p)/(p^2 * n))
    mean = 1 / p
    stdtotal = np.sqrt((1 - p) / (p ** 2 * n))

    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    
    # Create histogram of sample means with density=True for proper PDF scaling
    plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)

    # Create and plot normal distribution curve
    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / stdtotal) ** 2)
    
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={mean:.3f}, $\sigma$={stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 1")
    plt.legend()
    plt.savefig(f'CLT_mode1_hist_ee25btech11004.png')  # X = 0, 1, 2
    plt.close(fig)


# ============================================================================
# Mode 2: Exponential Distribution
# Tests CLT with exponentially distributed random variables
# ============================================================================
if (mode ==2):
    # Scale parameter (lambda = 1/beta) for exponential distribution
    lam = float(sys.argv[4])
    matrix = np.zeros((N,n))
    averages = np.zeros((N))
    std = np.zeros((N))

    # Run N experiments, each generating n exponential samples
    for i in range(N):
        # Generate n samples from exponential distribution with scale = lam
        matrix[i] = np.random.exponential(scale=lam, size=n)
        averages[i] = np.average(matrix[i])
        std[i] = np.std(matrix[i])
    
    # Theoretical mean and standard deviation for Exponential
    # Mean: E[X] = lam (scale parameter), Std: lam/sqrt(n)
    mean = lam
    stdtotal = lam / np.sqrt(n)

    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    
    # Create histogram with density=True for proper PDF scaling
    plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    
    # Create normal distribution curve to overlay on histogram
    # Demonstrates CLT: sample means approach normal distribution
    x = np.linspace(averages.min(), averages.max(), 100)
    y = (1 / (stdtotal * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / stdtotal) ** 2)
    
    plt.plot(x, y, 'r-', linewidth=2, label=rf'Normal Distribution ($\mu$={mean:.3f}, $\sigma$={stdtotal:.3f})')
    plt.fill_between(x, y, alpha=0.19, color='red')
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 2")
    plt.legend()
    plt.savefig(f'CLT_mode2_hist_ee25btech11004.png')  # X = 0, 1, 2
    plt.close(fig)


# ============================================================================
# Mode 3: Markov Chain (Two-state)
# ============================================================================
if (mode ==3):
    # Transition probabilities for the Markov chain
    # p = P(0->1), q = P(1->0)
    p = float(sys.argv[4])
    q = float(sys.argv[5])
    
    # Matrix to store N Markov chain sequences, each of length n
    matrix = np.zeros((N, n))
    averages = np.zeros((N))
    std = np.zeros((N))
    
    # Initial state: P(X_0 = 1) = p/(p+q) - stationary distribution
    matrix[:, 0] = np.random.binomial(n=1, p=p/(p+q), size=N)
    
    # Generate Markov chain samples for each experiment
    # X_{t+1} depends on X_t (samples are correlated)
    for i in range(1, n):
        for k in range(N):
            if matrix[k][i-1] == 0:
                # If previous state was 0, transition to 1 with probability p
                matrix[k][i] = np.random.binomial(n=1, p=p, size=1)
            else:
                # If previous state was 1, stay at 1 with probability 1-q
                matrix[k][i] = np.random.binomial(n=1, p=1-q, size=1)
    
    # Compute sample means and standard deviations for each chain
    for i in range(N):
        averages[i] = np.average(matrix[i])
        std[i] = np.std(matrix[i])

    # For Markov chain, use sample statistics (theoretical is more complex due to correlation)
    mean = np.average(averages)
    stdtotal = np.sqrt(np.average(std**2)/n)

    # Create histogram visualization with density=True for proper scaling
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    plt.hist(averages, bins='sqrt', density=True, edgecolor='black', alpha=0.7)
    counts, bins, patches = plt.hist(averages, bins='sqrt', edgecolor='black', alpha=0.7)
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Mode 3")
    plt.savefig(f'CLT_mode3_hist_ee25btech11004.png')
    plt.close(fig)



