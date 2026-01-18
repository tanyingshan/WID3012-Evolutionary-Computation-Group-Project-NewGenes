from ga_core import *

for pop in [50, 100, 300]:
    gens = run_ga(
        pop_size=pop,
        max_gen=20000,
        mut_rate=0.1,
        crossover=two_point,
        selection=tournament_selection
    )
    print(f"Population {pop} | Generations:", gens)
