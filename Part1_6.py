from ga_core import run_ga 

selection = "tournament"
elite = True

# Different Selection Technique experiment
gen, best_ind, best_fit = run_ga(
    pop_size=200,
    max_gen=20000,
    mut_rate=0.1,   
    crossover="two_point", 
    selection=selection,
    elite=elite
)

print("\n===== EXPERIMENT RESULT (DIFFERENT SELECTION TECHNIQUE)=====")
print("Selection Type:", selection)
print("Elite:", elite)
print("Generations Needed:", gen)
print("Best Individual:", best_ind)
print("Best Fitness:", best_fit)