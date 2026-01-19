import random

# ---------- Individual ----------
def create_individual():
    return [
        random.uniform(0.0, 4.0),        # CGPA
        random.randint(1, 10),           # Handsomeness
        random.uniform(140.0, 200.0),    # Height
        random.randint(1, 10),           # Kindness
        random.randint(0, 100),          # Coding Skill
        random.randint(1, 10),           # Creativity
        random.randint(0, 100),          # Stamina
        random.randint(0, 1)             # Toxic Behavior
    ]

# ---------- Fitness ----------
def fitness(ind):
    x1, x2, x3, x4, x5, x6, x7, x8 = ind
    penalty = -500 if x8 == 1 else 0
    return (
        30*x1 + 5*x2 + 0.5*x3 +
        (x4 ** 2) + 0.8*x5 +
        4*x6 + 0.1*x7 + penalty
    )

# ---------- Selection ----------
def tournament_selection(pop, k=3):
    return max(random.sample(pop, k), key=fitness)

def roulette_selection(pop):
    total = sum(fitness(ind) for ind in pop)
    pick = random.uniform(0, total)
    current = 0
    for ind in pop:
        current += fitness(ind)
        if current >= pick:
            return ind

def elitism(pop, elite_size=1):
    return sorted(pop, key=fitness, reverse=True)[:elite_size]

# ---------- Crossover ----------
def one_point(p1, p2):
    pt = random.randint(1, len(p1)-1)
    return p1[:pt]+p2[pt:], p2[:pt]+p1[pt:]

def two_point(p1, p2):
    a, b = sorted(random.sample(range(len(p1)), 2))
    return (
        p1[:a]+p2[a:b]+p1[b:],
        p2[:a]+p1[a:b]+p2[b:]
    )

def uniform(p1, p2):
    c1, c2 = [], []
    for g1, g2 in zip(p1, p2):
        if random.random() < 0.5:
            c1.append(g1); c2.append(g2)
        else:
            c1.append(g2); c2.append(g1)
    return c1, c2

def elitism_selection(pop):
    return max(pop, key=fitness)

# ---------- Mutation ----------
def mutate(ind, rate):
    for i in range(len(ind)):
        if random.random() < rate:
            ind[i] = create_individual()[i]

# ---------- GA Runner ----------
def run_ga(pop_size, max_gen, mut_rate, crossover, selection):
    population = [create_individual() for _ in range(pop_size)]
    best = -1e9
    stagnant = 0

    for gen in range(max_gen):
        new_pop = [max(population, key=fitness)]

        while len(new_pop) < pop_size:
            p1 = selection(population)
            p2 = selection(population)

            if crossover:
                c1, c2 = crossover(p1, p2)
            else:
                c1, c2 = p1[:], p2[:]

            mutate(c1, mut_rate)
            mutate(c2, mut_rate)
            new_pop.extend([c1, c2])

        population = new_pop[:pop_size]
        current = fitness(max(population, key=fitness))

        if current > best:
            best = current
            stagnant = 0
        else:
            stagnant += 1

        if stagnant > 200:
            return gen

    return max_gen