
import sys
import numpy as np
import math
import matplotlib.pyplot as plt
from scipy.stats import norm

mode = int(sys.argv[1])
mean = float(sys.argv[2])
sdv = np.sqrt(float(sys.argv[3]))  # Convert variance to standard deviation
samples = int(sys.argv[4])

# ============================================================================
# Mode 0: Rejection Sampling
# ============================================================================
if(mode == 0):
    np.random.seed(42)
    array = []         # Store accepted samples
    iter_counts = []   # Track number of iterations per accepted sample
    counter = 0        # Count of accepted samples
    
    # Create x values for plotting the theoretical normal PDF
    x = np.linspace(mean - 4*sdv, mean + 4*sdv, 1000)
    y = norm.pdf(x, mean, sdv)
    
    # Rejection sampling loop
    while counter < samples:
        n_iter = 0
        while True:
            n_iter += 1
            
            # Generate two uniform random variables
            u1 = np.random.uniform(0, 1)
            u2 = np.random.uniform(0, 1)
            
            # Generate sample from exponential distribution (rate = 1)
            # Using -log(1-u1) which is equivalent to Exp(1)
            val = -math.log(1 - u1)
            
            # Acceptance criterion: compare with normal PDF ratio
            if u2 <= np.exp(-((val - 1)**2) / 2):
                # Accept the sample with 50% probability for + or - (symmetry)
                prob = np.random.uniform(0, 1)
                if prob >= 0.5:
                    array.append(val * sdv + mean)   # Positive branch
                else:
                    array.append(-val * sdv + mean)  # Negative branch
                
                iter_counts.append(n_iter)
                counter += 1
                break

    bins = int(np.sqrt(samples)) if samples > 0 else 1
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    plt.plot(x, y, label=f'Normal Distribution ($\mu$={mean}, $\sigma$={sdv})')
    plt.fill_between(x, y, alpha=0.2)
    plt.hist(array, bins=bins, density=True, edgecolor='black', alpha=0.7, label='Sample Histogram')
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 0: Normal Samples (Rejection)")
    plt.legend()
    plt.savefig("gauss_sampling_hist_0_ee25btech11004.png")
    plt.close(fig)

    # =========================================================================
    # Plot 2: Histogram of iteration counts (shows geometric distribution)
    # =========================================================================
    fig2 = plt.figure(figsize=(6,6))
    ax2 = fig2.add_subplot(111)
    plt.hist(iter_counts, bins=bins, density=True, edgecolor='black', alpha=0.7, label='Empirical')
    
    # Overlay theoretical geometric PDF
    c = np.mean(iter_counts)  # Estimated mean number of iterations
    n_vals = np.arange(1, max(iter_counts) + 1)
    geom_p = 1.0 / c          # Geometric distribution parameter
    geom_pdf = geom_p * (1 - geom_p)**(n_vals - 1)
    plt.plot(n_vals, geom_pdf, 'r-', lw=2, label=f'Geometric PDF (mean={c:.2f})')
    
    plt.xlabel("Number of Iterations (N)")
    plt.ylabel("Probability")
    plt.title("Histogram of Iterations N (Mode 0)")
    plt.legend()
    plt.savefig("gauss_iterpdf_hist_0_ee25btech11004.png")
    plt.close(fig2)

# ============================================================================
# Mode 1: Polar Method (Box-Muller Transform)
# ============================================================================
if (mode == 1):
    counter = 0
    arr = []
    
    # Create x values for plotting
    x = np.linspace(mean - 4*sdv, mean + 4*sdv, 1000)
    y = norm.pdf(x, mean, sdv)
    
    # Polar method sampling loop
    while counter < samples:
        # Generate two uniform random variables in [-1, 1]
        v1 = 2 * np.random.uniform(0, 1) - 1
        v2 = 2 * np.random.uniform(0, 1) - 1
        
        # Compute squared distance from origin
        s = v1**2 + v2**2
        
        # Reject points outside the unit circle
        if s > 1:
            continue
        else:
            arr.append(v1 * np.sqrt(-2 * np.log(s)) / s * sdv + mean)
            counter += 1

    bins = int(np.sqrt(samples)) if samples > 0 else 1
    fig = plt.figure(figsize = (6,6))
    ax = fig.add_subplot(111)
    plt.plot(x, y, label=f'Normal Distribution ($\mu$={mean}, $\sigma$={sdv})')
    plt.fill_between(x, y, alpha=0.2)
    plt.hist(arr, bins=bins, density=True, edgecolor='black', alpha=0.7, label='Sample Histogram')
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.title("Mode 1: Normal Samples (Polar)")
    plt.legend()
    plt.savefig("gauss_sampling_hist_1_ee25btech11004.png")
    plt.close(fig)

    