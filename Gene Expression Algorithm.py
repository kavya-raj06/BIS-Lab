
import random

# 1. Define objective function
def objective(x, y):
    return x**2 + y**2

# 2. Initialize parameters
population_size = 10
num_genes = 2
gene_length = 8
mutation_rate = 0.01
crossover_rate = 0.8
generations = 100

# 3. Initialize population
population = [
    [[random.randint(0, 1) for _ in range(gene_length)]
     for _ in range(num_genes)]
    for _ in range(population_size)
]

# 4. Gene expression: Binary to decimal
def express(gene):
    decimal = int("".join(map(str, gene)), 2)
    return -10 + (decimal / 255) * 20

# Calculate fitness
def fitness(chromosome):
    x = express(chromosome[0])
    y = express(chromosome[1])
    return objective(x, y)

# 5. Selection (Tournament Selection)
def selection(population):
    a, b = random.sample(population, 2)
    return a if fitness(a) < fitness(b) else b

# 6. Crossover
def crossover(p1, p2):
    child1, child2 = [], []

    for g in range(num_genes):
        if random.random() < crossover_rate:
            point = random.randint(1, gene_length - 1)

            c1 = p1[g][:point] + p2[g][point:]
            c2 = p2[g][:point] + p1[g][point:]
        else:
            c1, c2 = p1[g][:], p2[g][:]

        child1.append(c1)
        child2.append(c2)

    return child1, child2

# 7. Mutation
def mutation(child):
    for gene in child:
        for i in range(gene_length):
            if random.random() < mutation_rate:
                gene[i] = 1 - gene[i]
    return child

# 8-9. Evolution over generations
for gen in range(generations):
    new_population = []

    while len(new_population) < population_size:
        p1 = selection(population)
        p2 = selection(population)

        c1, c2 = crossover(p1, p2)

        new_population.append(mutation(c1))
        if len(new_population) < population_size:
            new_population.append(mutation(c2))

    population = new_population

# 10. Output best solution
best = min(population, key=fitness)

x = express(best[0])
y = express(best[1])

print("Best Solution:", x, y)
print("Best Fitness:", fitness(best))
