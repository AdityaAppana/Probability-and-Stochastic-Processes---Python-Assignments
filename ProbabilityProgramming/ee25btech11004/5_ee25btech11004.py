import sys
import numpy as np
import matplotlib.pyplot as plt

def simulate_queue(N, lam, mu, service_dist):
    # Note: np.random.exponential takes the 'scale' parameter which is (1/lambda)
    X = np.random.exponential(1.0 / lam, N)
    
    # Arrival times are the cumulative sum of inter-arrival times
    A = np.cumsum(X)
    
    # Service times Y_i based on the specified distribution
    if service_dist == 'exponential':
        Y = np.random.exponential(1.0 / mu, N)
    elif service_dist == 'uniform':
        # Strictly Uniform([0, 1]) as per assignment instructions
        Y = np.random.uniform(0, 1.0, N)
    else:
        raise ValueError("Invalid service distribution. Use 'exponential' or 'uniform'.")
        
    D = np.zeros(N) # Departure times
    T = np.zeros(N) # Wait time (System time)

    D[0] = A[0] + Y[0]
    T[0] = D[0] - A[0]

    for i in range(1, N):
        # Service starts either when the packet arrives or when the previous packet departs
        service_start = max(A[i], D[i-1])
        D[i] = service_start + Y[i]
        T[i] = D[i] - A[i]
        
    # Calculate running average T_bar(k)
    k_values = np.arange(1, N + 1)
    T_bar = np.cumsum(T) / k_values
    
    return k_values, T_bar

def main():
    # 1. Input Requirements parsing
    if len(sys.argv) != 6:
        print("Usage: python script_name.py N lambda1 lambda2 lambda3 mu")
        print("Example: python 5_ee25btech00000.py 1000 0.1 2.9 10 3")
        sys.exit(1)
        
    try:
        N = int(sys.argv[1])
        lambdas = [float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])]
        mu = float(sys.argv[5])
    except ValueError:
        print("Error: N must be an integer, and lambda/mu parameters must be numbers.")
        sys.exit(1)
    
    # 3(a). Figure 1: Exponential Service Times
    plt.figure(figsize=(10, 6))
    for lam in lambdas:
        k_vals, T_bar = simulate_queue(N, lam, mu, 'exponential')
        plt.plot(k_vals, T_bar, label=f'$\\lambda={lam}$')
        
    plt.title(f'Running Average System Time vs $k$ (Exponential Service, $\\mu={mu}$)')
    plt.xlabel('Packet index ($k$)')
    plt.ylabel('Running Average System Time $\\bar{T}(k)$')
    plt.legend(title='Arrival Rates')
    plt.grid(True)
    plt.tight_layout()
    # plt.savefig('figure1_exponential.png') # Uncomment to save figure
    plt.show()
    
    # 3(b). Figure 2: Uniform Service Times
    plt.figure(figsize=(10, 6))
    for lam in lambdas:
        k_vals, T_bar = simulate_queue(N, lam, mu, 'uniform')
        plt.plot(k_vals, T_bar, label=f'$\\lambda={lam}$')
        
    plt.title(f'Running Average System Time vs $k$ (Uniform Service, $\\mu={mu}$)')
    plt.xlabel('Packet index ($k$)')
    plt.ylabel('Running Average System Time $\\bar{T}(k)$')
    plt.legend(title='Arrival Rates')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('figure2_uniform.png')
    plt.show()

if __name__ == "__main__":
    main()

# =============================================================================
# 4. Observations:
#
# (a) Does the running average system time converge to a constant or keep 
#     increasing as k grows?
#     - For lambda_1 < mu (e.g., lambda=0.1, mu=3): The running average system 
#       time converges to a constant steady-state value as k grows.
#     - For lambda_2 ≈ mu (e.g., lambda=2.9, mu=3): The running average heavily 
#       fluctuates and tends to drift upwards slowly.
#     - For lambda_3 > mu (e.g., lambda=10, mu=3): The running average keeps 
#       increasing linearly and indefinitely as k grows.
#
# (b) How does the relationship between lambda and mu affect the stability 
#     of the queue?
#     - The stability of the queue is determined by the traffic intensity 
#       ratio (lambda / mu).
#     - When lambda < mu, the service rate is faster than the arrival rate. 
#       The system clears out efficiently, keeping the queue stable.
#     - When lambda >= mu, the packets arrive faster than (or exactly as fast 
#       as) they can be serviced. The server cannot keep up, rendering the 
#       queue fundamentally unstable as the backlog grows to infinity.
# =============================================================================