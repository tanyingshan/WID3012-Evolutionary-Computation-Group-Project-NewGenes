import random
import copy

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
    raw_score = 30*x1 + 5*x2 + 0.5*x3 + (x4**2) + 0.8*x5 + 4*x6 + 0.1*x7 + penalty
    return max(1.0, raw_score)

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

def rank_selection(sorted_pop, total_ranks):
    pick = random.uniform(0, total_ranks)
    current = 0
    N = len(sorted_pop)
    for i, ind in enumerate(sorted_pop):
        rank = N - i 
        current += rank
        if current >= pick:
            return ind

def select_parent(pop, selection_type):
    if selection_type == "roulette":
        return roulette_selection(pop)
    else:
        return tournament_selection(pop)


# ---------- Crossover ----------
def one_point(p1, p2):
    pt = random.randint(1, len(p1)-1)
    return p1[:pt]+p2[pt:], p2[:pt]+p1[pt:]

def two_point(p1, p2):
    a, b = sorted(random.sample(range(len(p1)), 2))
    return p1[:a]+p2[a:b]+p1[b:], p2[:a]+p1[a:b]+p2[b:]

def uniform(p1, p2):
    c1, c2 = [], []
    for g1, g2 in zip(p1, p2):
        if random.random() < 0.5:
            c1.append(g1); c2.append(g2)
        else:
            c1.append(g2); c2.append(g1)
    return c1, c2

# ---------- Mutation ----------
def mutate(ind, rate):
    for i in range(len(ind)):
        if random.random() < rate:
            ind[i] = create_individual()[i]

# ---------- GA Runner ----------
def run_ga(pop_size, max_gen, mut_rate, crossover, selection, elite):
    # Initialize population
    population = [create_individual() for _ in range(pop_size)]
    best_fitness = -1e9
    stagnant = 0

    # Map string to crossover function
    crossover_func = {
        "one_point": one_point,
        "two_point": two_point,
        "uniform": uniform
    }.get(crossover, None)

    for generation in range(max_gen):
        new_population = []

        if selection == "rank":
            # Sort descending (Best first)
            pop_sorted = sorted(population, key=fitness, reverse=True)
            # Sum of ranks 1..N = N*(N+1)/2
            total_ranks = pop_size * (pop_size + 1) / 2

        # ----- Elitism: preserve best individual -----
        if elite:
            best_ind = max(population, key=fitness)
            new_population.append(copy.deepcopy(best_ind))

        # ----- Generate new population -----
        while len(new_population) < pop_size:
            # Select Parents
            if selection == "rank":
                # Use the pre-sorted list and pre-calculated total
                p1 = rank_selection(pop_sorted, total_ranks)
                p2 = rank_selection(pop_sorted, total_ranks)
            else:
                p1 = select_parent(population, selection)
                p2 = select_parent(population, selection)

            # Apply crossover if any
            if crossover_func:
                c1, c2 = crossover_func(p1, p2)
            else:
                c1, c2 = p1[:], p2[:]

            # Apply mutation
            mutate(c1, mut_rate)
            mutate(c2, mut_rate)

            new_population.extend([c1, c2])

        # Trim to population size
        population = new_population[:pop_size]

        # Track best fitness
        current_best_ind = max(population, key=fitness)
        current_best_fit = fitness(current_best_ind)

        # Print progress every 100 generations
        if generation % 100 == 0:
            print(f"Gen {generation} | Best Fitness: {current_best_fit:.2f}")

        # Check improvement
        if current_best_fit > best_fitness:
            best_fitness = current_best_fit
            stagnant = 0
        else:
            stagnant += 1

        # Early stop if no improvement for 200 generations
        if stagnant > 200:
            print(f"Stopping early at generation {generation} due to stagnation.")
            return generation, current_best_ind, current_best_fit

    return max_gen, current_best_ind, current_best_fit
