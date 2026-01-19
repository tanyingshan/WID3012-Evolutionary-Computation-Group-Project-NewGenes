from ga_core import run_ga 

# Mutation only experiment
mut_rate = 0.1

gen, best_ind, best_fit = run_ga(
    pop_size=100,
    max_gen=20000,
    mut_rate=mut_rate,
    crossover=None, 
    selection="tournament",
    elite=False
)

print("\n===== EXPERIMENT RESULT (MUTATION ONLY)=====")
print("Mutation Rate:", mut_rate)
print("Generations Needed:", gen)
print("Best Individual:", best_ind)
print("Best Fitness:", best_fit)
