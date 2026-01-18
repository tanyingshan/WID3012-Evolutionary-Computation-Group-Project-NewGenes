from ga_core import *

gens = run_ga(
    pop_size=100,
    max_gen=20000,
    mut_rate=0.0,
    crossover=one_point,
    selection=tournament_selection
)

print("Crossover Only | Generations:", gens)
