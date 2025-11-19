from sympy import symbols, Or, Not, Implies, satisfiable

Rain = symbols('Rain')
Hagrid = symbols('Harry_Visited_Hagrid')
Dumbledore = symbols('Harry_Visited_Dumbledore')

sentence_1 = Implies(Rain, Hagrid)
sentence_2 = Or(Hagrid, Dumbledore) & Not(Hagrid & Dumbledore)
sentence_3 = Dumbledore

knowledge_base = sentence_1 & sentence_2 & sentence_3

solution = satisfiable(knowledge_base, all_models=True)

for model in solution:
    if model[Rain]:
        print("It rained today.")
    else:
        print("There is no rain today.")
