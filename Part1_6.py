from ga_core import *

selections = {
    "Roulette": roulette_selection,
    "Tournament": tournament_selection,
    "Elitism": tournament_selection
}

for name, sel in selections.items():
    gens = run_ga(
        pop_size=200,
        max_gen=20000,
        mut_rate=0.1,
        crossover=two_point,
        selection=sel
    )
    print(name, "| Generations:", gens)
