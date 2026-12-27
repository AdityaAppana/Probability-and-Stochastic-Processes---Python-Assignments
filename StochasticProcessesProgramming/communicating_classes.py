import numpy as np

# The Transition Probability Matrix from your assignment
TPM = np.array([[0,   0.5, 0.5, 0,   0,   0  ],
                [0.2, 0,   0.8, 0,   0,   0  ],
                [0,   0,   0,   0.5, 0.5, 0  ],
                [0,   0,   0,   0,   0.4, 0.6],
                [0,   0,   0,   0.5, 0,   0.5],
                [0,   0,   0,   0.3, 0.7, 0  ]])

num_states = TPM.shape[0]

# Step 1 & 2: Create Adjacency matrix (A) and add Identity matrix (I)
# We use > 0 to turn probabilities into simple 1s and 0s
C = (TPM > 0).astype(int) + np.eye(num_states, dtype=int)

# Step 3: Find the Reachability Matrix (R)
# Multiply the matrix by itself N-1 times using boolean logic
R = C
for _ in range(num_states - 1):
    R = np.dot(R, C)
    R = (R > 0).astype(int) # Keeps values as strictly 1 or 0

# Step 4: Extract the communicating classes
communicating_classes = []
visited = set()

for i in range(num_states):
    if i not in visited:
        current_class = []
        for j in range(num_states):
            # Mutual reachability rule: i can reach j AND j can reach i
            if R[i, j] == 1 and R[j, i] == 1:
                current_class.append(j)
                visited.add(j)
        communicating_classes.append(current_class)

# --- Print the Results ---
print("Reachability Matrix (R):")
print(R)

print("\nCommunicating Classes:")
for idx, c in enumerate(communicating_classes):
    print(f"Class {idx + 1}: States {c}")