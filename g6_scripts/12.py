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

Z_ = [
    # Cancion(id) | duracion | es Balada | es Tango | es Clasico
    [1, 4, 1, 0, 0],
    [2, 5, 0, 1, 0],
    [3, 3, 1, 0, 0],
    [4, 2, 0, 1, 0],
    [5, 4, 1, 0, 0],
    [6, 3, 0, 1, 0],
    [7, 5, 0, 0, 1],
    [8, 4, 1, 1, 0]
]


Rango_l = range(1, 3)
Rango_i = range(1, len(Z_)+1)
Nx = 2 * len(Z_)



# 1. Definir variables

x = [f"x_{l}_{i}" for l in Rango_l for i in Rango_i] # if i != j

prob.variables.add(
    names=x,
    types=['I'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)

prob.variables.add(
    names=['delta'],
    types=['I'] * 1,
    lb=[0] * 1,
    ub=[1] * 1
)



print("\n--- Variables ---")
nombres_vars = prob.variables.get_names()
for nombre in nombres_vars:
    print(f"{nombre}")



# 2. Función objetivo:
prob.objective.set_sense(prob.objective.sense.minimize)
prob.objective.set_linear([])


# 3. Añadir restricciones

# Todo tema debe tener un lado
for i in Rango_i:
    vars = []
    nums = []
    for l in Rango_l:
        vars.append(f"x_{l}_{i}")
        nums.append(1)
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["E"],
        rhs=[1.0]
    )

# Limites de segundos en cada lado: 14 a 16 minutos
for l in Rango_l:
    vars = []
    nums = []
    for i in Rango_i:
        vars.append(f"x_{l}_{i}")
        nums.append(Z_[i-1][1])
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["G"],
        rhs=[14.0]
    )

for l in Rango_l:
    vars = []
    nums = []
    for i in Rango_i:
        vars.append(f"x_{l}_{i}")
        nums.append(Z_[i-1][1])
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["L"],
        rhs=[16.0]
    )


# Exactamente 2 baladas por cada lado
for l in Rango_l:
    vars = []
    nums = []
    for i in Rango_i:
        vars.append(f"x_{l}_{i}")
        nums.append(Z_[i-1][2])
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["E"],
        rhs=[2.0]
    )

# Al menos 3 tangos en lado 1
vars = []
nums = []
for i in Rango_i:
    vars.append(f"x_{1}_{i}")
    nums.append(Z_[i-1][3])
prob.linear_constraints.add(
    lin_expr=[[vars, nums]],
    senses=["G"],
    rhs=[3.0]
)


# Tema 5 o 6 en lado 1
vars = ["x_1_5", "x_1_6"]
prob.linear_constraints.add(
    lin_expr=[[vars, [1]*len(vars)]],
    senses=["G"],
    rhs=[1.0]
)


# Temas 2 y 4 en lado 1 => Tema 5 en lado 2
vars = ["x_1_2", "x_1_4", "delta"]
prob.linear_constraints.add(
    lin_expr=[[vars, [1]*2 + [-1.0]]],
    senses=["L"],
    rhs=[1.0]
)

vars = ["delta", "x_2_5"]
prob.linear_constraints.add(
    lin_expr=[[vars, [1.0] + [-1.0]]],
    senses=["L"],
    rhs=[0.0]
)



# 4. Resolver el problema
prob.solve()


# 5. Mostrar resultados
print("\n--- Resultados ---")
status = prob.solution.get_status()
print(f"Estado de la solución: {prob.solution.get_status_string(status)}")


# Aceptar cualquier estado de solucion optima
if status in [prob.solution.status.MIP_optimal, prob.solution.status.optimal]:
    print(f"Valor óptimo de la función objetivo: {prob.solution.get_objective_value():.2f}")
    
    print("\n--- Valores de las variables ---")
    nombres_vars = prob.variables.get_names()
    valores_vars = prob.solution.get_values()
    for nombre, valor in zip(nombres_vars, valores_vars):
        print(f"{nombre} = {valor}")

else:
    print("No se encontró solución óptima")

# Guardo en un .lp (por si quiero verlo)
prob.write("C:/Users/Usuario/Desktop/invop/g6_scripts/ej_12.lp")  # Exporta a un archivo .lp
print("\nModelo exportado como 'modelo_completo.lp'")

