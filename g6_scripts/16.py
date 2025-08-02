import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 08")

import sys
prob.set_log_stream(sys.stdout)
prob.set_results_stream(sys.stdout)
prob.set_warning_stream(sys.stdout)
prob.set_error_stream(sys.stdout)

D_ = [
    [1, 4, 5, 7],
    [4, 1, 3, 5],
    [5, 3, 1, 2],
    [7, 5, 2, 1]
]

N_ = [
    # Cancion(id) | duracion | es Balada | es Tango | es Clasico
    [1, 50],
    [2, 80],
    [3, 100],
    [4, 60]
]


Rango_distritos = range(1, len(D_)+1)
Rango_visitador = range(1, 290+1)
Nx = len(D_) * 290


# 1. Definir variables


y = [f"y_{i}_{j}" for i in Rango_distritos for j in Rango_visitador]

prob.variables.add(
    names=y,
    types=['B'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)

n = [f"n_{i}" for i in Rango_distritos]

prob.variables.add(
    names=n,
    types=['I'] * len(D_),
    lb=[0] * len(D_),
    ub=[290] * len(D_)
)

w = [f"w_{i}" for i in Rango_distritos]

prob.variables.add(
    names=w,
    types=['B'] * len(D_),
    lb=[0] * len(D_),
    ub=[1] * len(D_)
)

F = [f"F_{k}_{j}" for k in Rango_distritos for j in Rango_visitador] # if i != j

prob.variables.add(
    names=F,
    types=['I'] * Nx,
    lb=[0] * Nx,
    ub=[len(D_)] * Nx
)


a = [f"a_{k}_{j}" for k in Rango_distritos for j in Rango_visitador] # if i != j

prob.variables.add(
    names=a,
    types=['I'] * Nx,
    lb=[0] * Nx,
    ub=[len(D_)] * Nx
)



print("\n--- Variables ---")
nombres_vars = prob.variables.get_names()
for nombre in nombres_vars:
    print(f"{nombre}")












# 2. Función objetivo:

prob.objective.set_sense(prob.objective.sense.minimize)
objetivo = []

for i in Rango_distritos:
    nombre = f"n_{i}"
    coef = 8000
    objetivo.append((nombre, coef))

for i in Rango_distritos:
    nombre = f"w_{i}"
    coef = 88000
    objetivo.append((nombre, coef))

prob.objective.set_linear(objetivo)






# 3. Añadir restricciones

# Acoto a la suma en i de los y_i_j
for j in Rango_visitador:
    vars = []
    nums = []
    for i in Rango_distritos:
        vars.append(f"y_{i}_{j}")
        nums.append(1)
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["L"],
        rhs=[1.0]
    )


# Defino a n_i
for i in Rango_distritos:
    vars = []
    nums = []
    for j in Rango_visitador:
        vars.append(f"y_{i}_{j}")
        nums.append(1)
    vars.append(f"n_{i}")
    nums.append(-1)
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["E"],
        rhs=[0.0]
    )


# Defino a w_i
for i in Rango_distritos:
    vars = [f"w_{i}", f"n_{i}"]
    nums = [290, -1]
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["G"],
        rhs=[0.0]
    )

    vars = [f"w_{i}", f"n_{i}"]
    nums = [1, -1]
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["L"],
        rhs=[0.0]
    )




# Cada visitador existente trabaja a lo sumo 160hs; cada trabajador inexistente trabaja 0hs
# (creo que esto esta parte no está mal para este problema,
#  pero si agrego restricciones sobre, por ejemplo, n_1 <= 3, se rompe)
for i in Rango_distritos:
    total_horas = sum(D_[i-1][k-1] * N_[k-1][1] for k in Rango_distritos)
    prob.linear_constraints.add(
        lin_expr=[cplex.SparsePair(ind=[f"n_{i}"], val=[160])],
        senses=["G"],
        rhs=[total_horas]
    )

for j in Rango_visitador:
    total_horas = sum(D_[i-1][k-1] * N_[k-1][1] for k in Rango_distritos)
    prob.linear_constraints.add(
        lin_expr=[cplex.SparsePair(ind=[f"n_{i}"], val=[160])],
        senses=["L"],
        rhs=[160]
    )



# 4. Resolver el problema
prob.solve()


# 5. Mostrar resultados
print("\n--- Resultados ---")
status = prob.solution.get_status()
print(f"Estado de la solución: {prob.solution.get_status_string(status)}")


# Aceptar cualquier estado de solucion optima
if status in [prob.solution.status.MIP_optimal, prob.solution.status.optimal]:    
    print("\n--- Valores de las variables ---")
    nombres_vars = prob.variables.get_names()
    valores_vars = prob.solution.get_values()
    for nombre, valor in zip(nombres_vars, valores_vars):
        if valor > 1e-6:
            print(f"{nombre} = {valor}")
    print(f"Valor óptimo de la función objetivo: {prob.solution.get_objective_value():.2f}")


else:
    print("No se encontró solución óptima")

# Guardo en un .lp (por si quiero verlo)
prob.write("C:/Users/Usuario/Desktop/invop/g6_scripts/ej_16.lp")  # Exporta a un archivo .lp
print("\nModelo exportado como 'modelo_completo.lp'")
