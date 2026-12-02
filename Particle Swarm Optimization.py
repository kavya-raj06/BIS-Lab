
import random

# 1. Define the objective function
def objective(x):
    return x[0]**2 + x[1]**2

# 2. Initialize parameters
num_particles = 10
iterations = 100
w = 0.5       # Inertia weight
c1 = 1.5      # Cognitive coefficient
c2 = 1.5      # Social coefficient

# 3. Initialize particles
particles = [[random.uniform(-10, 10),
              random.uniform(-10, 10)]
             for _ in range(num_particles)]

velocities = [[random.uniform(-1, 1),
               random.uniform(-1, 1)]
              for _ in range(num_particles)]

# Initialize personal best positions
pbest = [p[:] for p in particles]

# Initialize global best position
gbest = min(pbest, key=objective)[:]

# 4-7. Evaluate, update and iterate
for iteration in range(iterations):

    for i in range(num_particles):

        # Evaluate fitness
        fitness = objective(particles[i])

        # Update personal best
        if fitness < objective(pbest[i]):
            pbest[i] = particles[i][:]

        # Update global best
        if objective(pbest[i]) < objective(gbest):
            gbest = pbest[i][:]

        # Update velocity and position
        for j in range(2):

            r1 = random.random()
            r2 = random.random()

            velocities[i][j] = (
                w * velocities[i][j]
                + c1 * r1 * (pbest[i][j] - particles[i][j])
                + c2 * r2 * (gbest[j] - particles[i][j])
            )

            particles[i][j] += velocities[i][j]

# 8. Output best solution
print("Best Position:", gbest)
print("Best Fitness:", objective(gbest))
