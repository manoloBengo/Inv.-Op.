import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 06")

# 1. Definir variables
# Variables: x1, x2 (enteras no negativas)
prob.variables.add(
    names=["x1", "x2", "x3", "x4", "c1", "c2", "c3", "c4"],
    types=[prob.variables.type.integer] * 8,  # Variables
    lb=[0,0,0,0,0,0,0,0]  # Límites inferiores (no negativas)
)

# 2. Función objetivo: Maximizar 9x1 + 4x2
prob.objective.set_sense(prob.objective.sense.minimize)
prob.objective.set_linear([("x1", 40.0), ("x2", 35.0), ("x3", 37.0), ("x4", 42.0)])

# 3. Añadir restricciones
prob.linear_constraints.add(
    lin_expr=[
        SparsePair(ind=["c1","c2","c3","c4"], val=[1.0, 1.0, 1.0, 1.0]),

        SparsePair(ind=["c1"], val=[1.0]),
        SparsePair(ind=["c2"], val=[1.0]),
        SparsePair(ind=["c3"], val=[1.0]),
        SparsePair(ind=["c4"], val=[1.0]),

        SparsePair(ind=["x1"], val=[1.0]),
        SparsePair(ind=["x2"], val=[1.0]),
        SparsePair(ind=["x3"], val=[1.0]),
        SparsePair(ind=["x4"], val=[1.0]),

        SparsePair(ind=["x1", "c1"], val=[1.0, -1.0]),
        SparsePair(ind=["x2", "c2"], val=[1.0, -1.0]),
        SparsePair(ind=["x3", "c3"], val=[1.0, -1.0]),
        SparsePair(ind=["x4", "c4"], val=[1.0, -1.0]),

        SparsePair(ind=["c1", "x1"], val=[1.0, -105.0]),
        SparsePair(ind=["c2", "x2"], val=[1.0, -105.0]),
        SparsePair(ind=["c3", "x3"], val=[1.0, -105.0]),
        SparsePair(ind=["c4", "x4"], val=[1.0, -105.0])

        #de arbol:
        #SparsePair(ind=["x4"], val=[1.0]),
        #SparsePair(ind=["x2"], val=[1.0]),
        #SparsePair(ind=["x3"], val=[1.0]),
        #SparsePair(ind=["x1"], val=[1.0]),

        ],
    senses=["E", "L"*4, "L"*4, "L"*4, "L"*4
            
            #de arbol:
            #"G", "G", "L", "G"
            ],  # "L" para <= ; "G" para >=; "E" para =.

    rhs=[285.0, 
         100.0, 90.0, 92.0, 105.0,
         1.0, 1.0, 1.0, 1.0,
         0.0, 0.0, 0.0, 0.0,
         0.0, 0.0, 0.0, 0.0

         #de arbol:
         #1.0,1.0,0.0,1.0
        ]    # Lados derechos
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

# Opcional: Exportar el modelo para verificación
#prob.write("modelo_entero.lp")
#print("\nModelo exportado como 'modelo_entero.lp'")