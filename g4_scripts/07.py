import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 07")

import sys
prob.set_log_stream(sys.stdout)
prob.set_results_stream(sys.stdout)
prob.set_warning_stream(sys.stdout)
prob.set_error_stream(sys.stdout)




# 1. Definir variables
# Variables: x1, x2 (enteras no negativas)
prob.variables.add(
    names=["x1", "x2", "x3", "x4", "x5", "x6", "x7", "x8"],
    types=[prob.variables.type.continuous] * 8,  # Variables
    lb=[0,0,0,0,0,0,0,0]  # Límites inferiores (no negativas)
)

# 2. Función objetivo: Maximizar 9x1 + 4x2
prob.objective.set_sense(prob.objective.sense.minimize)
prob.objective.set_linear([("x1", 12.0), ("x2", 14.0), ("x3", 15.0), ("x4", 20.0),
                           ("x5", 21.0), ("x6", 22.0), ("x7", 25.0), ("x8", 27.0)])


# 3. Añadir restricciones
prob.linear_constraints.add(
    lin_expr=[
        SparsePair(ind=["x1"], val=[1.0]),
        SparsePair(ind=["x2"], val=[1.0]),
        SparsePair(ind=["x3"], val=[1.0]),
        SparsePair(ind=["x4"], val=[1.0]),
        SparsePair(ind=["x5"], val=[1.0]),
        SparsePair(ind=["x6"], val=[1.0]),
        SparsePair(ind=["x7"], val=[1.0]),
        SparsePair(ind=["x8"], val=[1.0]),

        SparsePair(ind=["x1", "x4"], val=[1.0, -1.0]),
        SparsePair(ind=["x2", "x4"], val=[1.0, -1.0]),
        SparsePair(ind=["x2", "x5"], val=[1.0, -1.0]),
        SparsePair(ind=["x3", "x4", "x8"], val=[1.0, -1.0, -1.0]),

        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6", "x7", "x8"], val=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]),

        # preprocesamiento:
        SparsePair(ind=["x1"], val=[1.0]),
        SparsePair(ind=["x4"], val=[1.0]),

        #de arbol:
        SparsePair(ind=["x5"], val=[1.0]),
        #SparsePair(ind=["x2"], val=[1.0]),
        #SparsePair(ind=["x3"], val=[1.0]),
        #SparsePair(ind=["x1"], val=[1.0]),

        ],
    senses=["L"*8, "L"*4, "E"
            # preprocesamiento:
            "E", "E",
            #de arbol:
            "G"
            ],  # "L" para <= ; "G" para >=; "E" para =.

    rhs=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 
         0.0, 0.0, 0.0, 0.0,
         4.0,
         # preprocesamiento:
         1.0, 1.0,
         #de arbol:
         1.0
        ]    # Lados derechos
)


prob.parameters.mip.strategy.nodeselect.set(2)  # Estrategia de ramificación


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
