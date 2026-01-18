from ga_core import *

crossovers = {
    "One-Point": one_point,
    "Two-Point": two_point,
    "Uniform": uniform
}

for name, cross in crossovers.items():
    gens = run_ga(
        pop_size=200,
        max_gen=20000,
        mut_rate=0.1,
        crossover=cross,
        selection=tournament_selection
    )
    print(name, "| Generations:", gens)
