from ga_core import run_ga 

mut_rate = 0.1
crossover = "one_point"

# Mutation + Crossover experiment
gen, best_ind, best_fit = run_ga(
    pop_size=100,
    max_gen=20000,
    mut_rate=mut_rate,
    crossover=crossover, 
    selection="tournament",
    elite=False
)

print("\n===== EXPERIMENT RESULT (MUTATION + CROSSOVER)=====")
print("Mutation Rate:", mut_rate)
print("Crossover Type:", crossover)
print("Generations Needed:", gen)
print("Best Individual:", best_ind)
print("Best Fitness:", best_fit)
