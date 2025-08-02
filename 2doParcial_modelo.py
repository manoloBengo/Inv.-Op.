import cplex
from cplex import SparsePair


# Crear un objeto CPLEX
prob = cplex.Cplex()
prob.set_problem_name("Ejercicio 2p")

import sys
prob.set_log_stream(sys.stdout)
prob.set_results_stream(sys.stdout)
prob.set_warning_stream(sys.stdout)
prob.set_error_stream(sys.stdout)

# Demandas maximas: producto x mes
Demanda_ = [[5300, 1200, 7400, 5300],
      [4500, 5400, 6500, 7200],
      [4400, 6700, 12500, 13200]]

Precio_ = [124, 109, 115]
SetUp_ = [150000, 150000, 100000]
Costo_ = [74, 53, 65]
ProdMax_ = [7500, 9450, 8550]
ProdMin_ = [200, 200, 160]
Almacenar_ = [3.5, 4.0, 3.0]

Rango_meses = range(1, 4+1)
Rango_prods = range(1, 3+1)
Nx = len(Demanda_) * len(Demanda_[0])
M = 1000000


# 1. Definir variables

# Cantidad producida de i en el mes j
x = [f"x_{i}_{j}" for i in Rango_prods for j in Rango_meses]
prob.variables.add(
    names=x,
    types=['I'] * Nx,
    lb=[0] * Nx,
    ub=[10000] * Nx
)

# A fin de mes j, la cantidad de prodcuto i en el almacen
a = [f"a_{i}_{j}" for i in Rango_prods for j in Rango_meses]
prob.variables.add(
    names=a,
    types=['I'] * Nx,
    lb=[0] * Nx
)

# Se produce i en el mes j
p = [f"p_{i}_{j}" for i in Rango_prods for j in Rango_meses]
prob.variables.add(
    names=p,
    types=['B'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)

# Cantidad vendida de i en el mes j
v = [f"v_{i}_{j}" for i in Rango_prods for j in Rango_meses]
prob.variables.add(
    names=v,
    types=['I'] * Nx,
    lb=[0] * Nx
)



print("\n--- Variables ---")
nombres_vars = prob.variables.get_names()
for nombre in nombres_vars:
    print(f"{nombre}")


# 2. Función objetivo:

prob.objective.set_sense(prob.objective.sense.maximize)
objetivo = []

for i in Rango_prods:
    for j in Rango_meses:
        nombre = f"v_{i}_{j}"
        coef = Precio_[i-1]
        objetivo.append((nombre, coef))

for i in Rango_prods:
    for j in Rango_meses:
        nombre = f"x_{i}_{j}"
        coef = -Costo_[i-1]
        objetivo.append((nombre, coef))

for i in Rango_prods:
    for j in Rango_meses:
        nombre = f"a_{i}_{j}"
        coef = -Almacenar_[i-1]
        objetivo.append((nombre, coef))

for i in Rango_prods:
    for j in Rango_meses:
        nombre = f"p_{i}_{j}"
        coef = -SetUp_[i-1]
        objetivo.append((nombre, coef))

prob.objective.set_linear(objetivo)



# 3. Añadir restricciones

# A lo sumo 800 unidades al finalizar el mes i
for j in Rango_meses:
    vars = []
    nums = []
    for i in Rango_prods:
        vars.append(f"a_{i}_{j}")
        nums.append(1)
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["L"],
        rhs=[800.0]
    )

# Topes de venta
for j in Rango_meses:
    for i in Rango_prods:
        prob.linear_constraints.add(
            lin_expr=[[[f"v_{i}_{j}"], [1.0]]],
            senses=["L"],
            rhs=[Demanda_[i-1][j-1]]
        )

# Topes de venta
for j in Rango_meses:
    for i in Rango_prods:
        prob.linear_constraints.add(
            lin_expr=[[[f"x_{i}_{j}", f"p_{i}_{j}"], [-1.0, ProdMin_[i-1]]]],
            senses=["L"],
            rhs=[0.0]
        )
        prob.linear_constraints.add(
            lin_expr=[[[f"x_{i}_{j}", f"p_{i}_{j}"], [1.0, -ProdMax_[i-1]]]],
            senses=["L"],
            rhs=[0.0]
        )

# Defino a_i_j, que debe respetar un historial de almacenamiento
for j in Rango_meses:
    for i in Rango_prods:
        vars = []
        nums = []
        for k in range(1, j+1):
            vars.append(f"x_{i}_{k}")
            nums.append(1.0)
            vars.append(f"v_{i}_{k}")
            nums.append(-1.0)
        vars.append(f"a_{i}_{j}")
        nums.append(-1.0)
        prob.linear_constraints.add(
            lin_expr=[[vars, nums]],
            senses=["E"],
            rhs=[0.0]
        )

# No puedo vender mas de (lo que produzco + lo que almaceno)
for j in Rango_meses:
    for i in Rango_prods:
        if i!= 1:
            prob.linear_constraints.add(
                lin_expr=[[[f"v_{i}_{j}", f"a_{i-1}_{j}", f"x_{i}_{j}"], [1.0, -1.0, -1.0]]],
                senses=["L"],
                rhs=[0.0]
            )
        else:
            prob.linear_constraints.add(
                lin_expr=[[[f"v_{i}_{j}", f"x_{i}_{j}"], [1.0, -1.0]]],
                senses=["L"],
                rhs=[0.0]
            )






# 4. Resolver el problema
prob.parameters.mip.tolerances.integrality.set(1e-09)  # Más estricto que el default (1e-05)
prob.parameters.mip.tolerances.absmipgap.set(0.0)      # Gap absoluto cero
prob.parameters.emphasis.numerical.set(1)              # Enfatizar precisión numérica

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
prob.write("C:/Users/Usuario/Desktop/invop/2doParcial_modelo.lp")  # Exporta a un archivo .lp
print("\nModelo exportado como 'modelo_completo.lp'")
