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

C_ = [36, 42, 45, 48, 54, 60]
Z_original = [[0, 21, 40, 59, 61, 42],
      [20, 0, 48, 65, 41, 20],
      [41, 48, 0, 28, 58, 39],
      [55, 72, 30, 0, 27, 48],
      [58, 39, 61, 30, 0, 28],
      [41, 22, 40, 50, 25, 0]
      ]

Z_ = [[0, 0, 1, 1, 1, 1],
      [0, 0, 1, 1, 1, 0],
      [1, 1, 0, 0, 1, 1],
      [1, 1, 1, 0, 0, 1],
      [1, 1, 1, 1, 0, 0],
      [1, 0, 1, 1, 0, 0]
      ]


# 1. Definir variables
# Variables: x1, x2 (enteras no negativas)
prob.variables.add(
    names=["x1", "x2", "x3", "x4", "x5", "x6"],
    types=[prob.variables.type.continuous] * 6,  # Variables
    lb=[0,0,0,0,0,0]  # Límites inferiores (no negativas)
)

# 2. Función objetivo: Maximizar 9x1 + 4x2
prob.objective.set_sense(prob.objective.sense.minimize)
prob.objective.set_linear([("x1", C_[0]), ("x2", C_[1]), ("x3", C_[2]),
                           ("x4", C_[3]), ("x5", C_[4]), ("x6", C_[5])])

# 3. Añadir restricciones
prob.linear_constraints.add(
    lin_expr=[
        SparsePair(ind=["x1"], val=[1.0]),
        SparsePair(ind=["x2"], val=[1.0]),
        SparsePair(ind=["x3"], val=[1.0]),
        SparsePair(ind=["x4"], val=[1.0]),
        SparsePair(ind=["x5"], val=[1.0]),
        SparsePair(ind=["x6"], val=[1.0]),

        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][0],Z_[1][0], Z_[2][0], Z_[3][0], Z_[4][0], Z_[5][0]]),
        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][1],Z_[1][1], Z_[2][1], Z_[3][1], Z_[4][1], Z_[5][1]]),
        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][2],Z_[1][2], Z_[2][2], Z_[3][2], Z_[4][2], Z_[5][2]]),
        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][3],Z_[1][3], Z_[2][3], Z_[3][3], Z_[4][3], Z_[5][3]]),
        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][4],Z_[1][4], Z_[2][4], Z_[3][4], Z_[4][4], Z_[5][4]]),
        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[Z_[0][5],Z_[1][5], Z_[2][5], Z_[3][5], Z_[4][5], Z_[5][5]]),

        SparsePair(ind=["x1", "x2", "x3", "x4", "x5", "x6"], val=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0]),

        # preprocesamiento:
        

        #de arbol:
        #SparsePair(ind=["x2"], val=[1.0]),
        #SparsePair(ind=["x3"], val=[1.0]),
        #SparsePair(ind=["x1"], val=[1.0]),

        ],
    senses=["L"*6, "G"*6, "E",
            # preprocesamiento:

            #de arbol:
            ],  # "L" para <= ; "G" para >=; "E" para =.

    rhs=[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 
         1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
         5.0,
         # preprocesamiento:
         
         #de arbol:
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
