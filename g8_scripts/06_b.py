import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 04 (voy modificando para cada item, pero la estructura del codigo es la misma)")

# 1. Definir variables
# Variables: x1, x2 (enteras no negativas)
prob.variables.add(
    names=["x1", "x2", "x3"],
    types=[prob.variables.type.continuous] * 3,  # Variables
    lb=[0, 0, 0]  # Límites inferiores (no negativas)
)

# 2. Función objetivo: Maximizar 9x1 + 4x2
prob.objective.set_sense(prob.objective.sense.maximize)
prob.objective.set_linear([("x1", 2.0), ("x2", 4.0), ("x3", 1.0)])

# 3. Añadir restricciones
prob.linear_constraints.add(
    lin_expr=[
        SparsePair(ind=["x1", "x2", "x3"], val=[3.0, 1.0, 2.0]),
        SparsePair(ind=["x1", "x2", "x3"], val=[1.0, 2.0, -1.0]),
        SparsePair(ind=["x1", "x2", "x3"], val=[2.0, 2.0, 0.0])
    ],
    senses=["L", "L", "L"],  # "L" para <= ; "G" para >=
    rhs=[12.0, 6.0, 9.0]    # Lados derechos
)

# 4. Resolver el problema
prob.solve()

# 5. Mostrar resultados
print("\n--- Resultados ---")
status = prob.solution.get_status()
print(f"Estado de la solución: {prob.solution.get_status_string(status)}")

# Aceptar cualquier estado de solución óptima
if status in [prob.solution.status.MIP_optimal, prob.solution.status.optimal]:
    print(f"Valor óptimo de la función objetivo: {prob.solution.get_objective_value():.2f}")
    
    print("\n--- Valores de las variables ---")
    nombres_vars = prob.variables.get_names()
    valores_vars = prob.solution.get_values()
    for nombre, valor in zip(nombres_vars, valores_vars):
        print(f"{nombre} = {valor}")


    

else:
    print("No se encontró solución óptima")
