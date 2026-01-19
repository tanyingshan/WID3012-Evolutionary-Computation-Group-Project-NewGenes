from ga_core import run_ga 

pop_size = 200

# Different Population size experiment
gen, best_ind, best_fit = run_ga(
    pop_size=pop_size,
    max_gen=20000,
    mut_rate=0.1,
    crossover="one_point", 
    selection="tournament",
    elite=False
)

print("\n===== EXPERIMENT RESULT (DIFFERENT POPULATION SIZE)=====")
print("Population Size:", pop_size)
print("Generations Needed:", gen)
print("Best Individual:", best_ind)
print("Best Fitness:", best_fit)
