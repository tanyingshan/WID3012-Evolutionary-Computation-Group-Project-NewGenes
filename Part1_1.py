from ga_core import *

gens = run_ga(
    pop_size=100,
    max_gen=20000,
    mut_rate=0.5,
    crossover=None,
    selection=tournament_selection
)

print("Mutation Only | Generations:", gens)
