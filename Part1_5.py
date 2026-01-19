from ga_core import run_ga 

crossover = "one_point"

# Different Crossover technique experiment

gen, best_ind, best_fit = run_ga(
    pop_size=200,
    max_gen=20000,
    mut_rate=0.1,
    crossover=crossover, 
    selection="tournament",
    elite=False
)

print("\n===== EXPERIMENT RESULT (DIFFERENT CROSSOVER TECHNIQUE)=====")
print("Crossover Type:", crossover)
print("Generations Needed:", gen)
print("Best Individual:", best_ind)
print("Best Fitness:", best_fit)