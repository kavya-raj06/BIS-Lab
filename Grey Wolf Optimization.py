import random

# 1. Define the objective function
def objective(x):
    return x[0]**2 + x[1]**2

# 2. Initialize parameters
num_wolves = 10
iterations = 100
dim = 2

# 3. Initialize population
wolves = [[random.uniform(-10, 10) for _ in range(dim)]
          for _ in range(num_wolves)]

# 4-6. Evaluate and update positions
for t in range(iterations):

    # Evaluate fitness and sort wolves
    wolves.sort(key=objective)

    # Identify alpha, beta and delta
    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    # Decrease a from 2 to 0
    a = 2 - 2 * t / iterations

    new_wolves = []

    for wolf in wolves:
        new_position = []

        for j in range(dim):

            # Random values
            r1, r2 = random.random(), random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2

            r1, r2 = random.random(), random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2

            r1, r2 = random.random(), random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2

            # Calculate distances
            D_alpha = abs(C1 * alpha[j] - wolf[j])
            D_beta = abs(C2 * beta[j] - wolf[j])
            D_delta = abs(C3 * delta[j] - wolf[j])

            # Calculate positions
            X1 = alpha[j] - A1 * D_alpha
            X2 = beta[j] - A2 * D_beta
            X3 = delta[j] - A3 * D_delta

            # Average the three positions
            new_position.append((X1 + X2 + X3) / 3)

        new_wolves.append(new_position)

    wolves = new_wolves

# 7. Output best solution
wolves.sort(key=objective)

best_wolf = wolves[0]

print("Best Position:", best_wolf)
print("Best Fitness:", objective(best_wolf))
!./gwo
