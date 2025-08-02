import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 04 (voy modificando para cada item, pero la estructura del codigo es la misma)")

# 1. Definir variables
# Variables: x1, x2 (enteras no negativas)
prob.variables.add(
    names=["x1", "x2"],
    types=[prob.variables.type.continuous] * 2,  # Variables
    lb=[0, 0]  # Límites inferiores (no negativas)
)

# 2. Función objetivo: Maximizar 9x1 + 4x2
prob.objective.set_sense(prob.objective.sense.maximize)
prob.objective.set_linear([("x1", 5.0), ("x2", 27.0)])

# 3. Añadir restricciones
prob.linear_constraints.add(
    lin_expr=[
        SparsePair(ind=["x1", "x2"], val=[2.0, 11.0]),
        SparsePair(ind=["x1", "x2"], val=[1.0, -1.0]),
        SparsePair(ind=["x1", "x2"], val=[0.0, 1.0]),
        SparsePair(ind=["x1", "x2"], val=[1.0, 0.0]),
        SparsePair(ind=["x1", "x2"], val=[0.0, 1.0])
    ],
    senses=["L", "L", "G", "L", "G"],  # "L" para <= ; "G" para >=
    rhs=[59.0, 7.0, 4.0, 7.0, 5.0]    # Lados derechos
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
    print(f"x1 = {prob.solution.get_values('x1')}")
    print(f"x2 = {prob.solution.get_values('x2')}")

else:
    print("No se encontró solución óptima")

# Opcional: Exportar el modelo para verificación
#prob.write("modelo_entero.lp")
#print("\nModelo exportado como 'modelo_entero.lp'")