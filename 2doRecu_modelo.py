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

D_ = [6000, 6500, 7000, 7500, 6500, 6000]


Rango_meses = range(1, len(D_)+1)
Nx = len(D_)
M = 7501


# 1. Definir variables

# Cantidad producida en el mes i
x = [f"x_{i}" for i in Rango_meses]
prob.variables.add(
    names=x,
    types=['I'] * Nx,
    lb=[0] * Nx,
    ub=[7501] * Nx
)

# Almacen en el mes i
a = [f"a_{i}" for i in Rango_meses]
prob.variables.add(
    names=a,
    types=['I'] * Nx,
    lb=[0] * Nx
)

# El mes i es 'Normal'
n = [f"n_{i}" for i in Rango_meses]
prob.variables.add(
    names=n,
    types=['B'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)

# El mes i es 'Extendido'
e = [f"e_{i}" for i in Rango_meses]
prob.variables.add(
    names=e,
    types=['B'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)

# El mes i pasó de ser Normal (en el mes i-1) a ser excluyente (mes i)
b = [f"b_{i}" for i in Rango_meses]
prob.variables.add(
    names=b,
    types=['B'] * Nx,
    lb=[0] * Nx,
    ub=[1] * Nx
)



print("\n--- Variables ---")
nombres_vars = prob.variables.get_names()
for nombre in nombres_vars:
    print(f"{nombre}")


# 2. Función objetivo:

prob.objective.set_sense(prob.objective.sense.minimize)
objetivo = []

for i in Rango_meses:
    nombre = f"a_{i}"
    coef = 2
    objetivo.append((nombre, coef))

for i in Rango_meses:
    nombre = f"n_{i}"
    coef = 100000
    objetivo.append((nombre, coef))

for i in Rango_meses:
    nombre = f"e_{i}"
    coef = 180000
    objetivo.append((nombre, coef))

for i in Rango_meses:
    nombre = f"b_{i}"
    coef = 15000
    objetivo.append((nombre, coef))

prob.objective.set_linear(objetivo)



# 3. Añadir restricciones

# (yo entregue...) Lo que almaceno, produzco y abastezco
"""for i in Rango_meses:
    vars = []
    nums = []
    suma = -3000
    for j in range(1,i+1):
        vars.append(f"x_{j}")
        nums.append(1)
    for j in range(1,i):
        vars.append(f"a_{j}")
        nums.append(1)
    for j in range(1,i+1):
        suma = suma + D_[j-1]
    print(vars)
    print(nums)
    vars.append(f"a_{i}")
    nums.append(-1)
    prob.linear_constraints.add(
        lin_expr=[[vars, nums]],
        senses=["E"],
        rhs=[suma]
    )"""

# (... pero ahora me corrijo) Lo que almaceno, produzco y abastezco
for i in Rango_meses:
    if i!=1:
        vars = [f"a_{i}", f"x_{i}", f"a_{i-1}"]
        nums = [-1.0, 1.0, 1.0]
        prob.linear_constraints.add(
            lin_expr=[[vars, nums]],
            senses=["E"],
            rhs=[D_[i-1]]
        )
    else:
        vars = [f"a_{i}", f"x_{i}"]
        nums = [-1.0, 1.0]       
        prob.linear_constraints.add(
            lin_expr=[[vars, nums]],
            senses=["E"],
            rhs=[D_[i-1] - 3000]
        )

# Defino los b_i, incluyendo al excepcional b_1
for i in Rango_meses:
    if i!=1:
        prob.linear_constraints.add(
            lin_expr=[[[f"e_{i}", f"b_{i}", f"n_{i-1}"], [-1.0, 2.0, -1.0]]],
            senses=["G"],
            rhs=[-1.0]
        )
        prob.linear_constraints.add(
            lin_expr=[[[f"e_{i}", f"b_{i}"], [1.0, -1.0]]],
            senses=["G"],
            rhs=[0.0]
        )
        prob.linear_constraints.add(
            lin_expr=[[[f"e_{i}", f"n_{i-1}"], [1.0, -1.0]]],
            senses=["G"],
            rhs=[0.0]
        )
    else:
        # b1 es igual a e1, pues se por el enunciado que el mes anterior al 1 fue Normal
        prob.linear_constraints.add(
            lin_expr=[[["e_1", "b_1"], [1.0, -1.0]]],
            senses=["E"],
            rhs=[0.0]
        )        


# Debo llegar con al menos 2000 unidades almacenadas al mes 6
prob.linear_constraints.add(
    lin_expr=[[["a_6"], [1.0]]],
    senses=["G"],
    rhs=[2000.0]
)

# Un mes es, o bien Normal, o bien Extendido, o bien sin produccion
for i in Rango_meses:
    prob.linear_constraints.add(
        lin_expr=[[[f"n_{i}", f"e_{i}"], [1.0, 1.0]]],
        senses=["L"],
        rhs=[1.0]
    )

# Si produzco en el mes i, que por lo menos sean 2000 unidades
for i in Rango_meses:
    prob.linear_constraints.add(
        lin_expr=[[[f"x_{i}", f"n_{i}", f"e_{i}"], [-1.0, M, M]]],
        senses=["G"],
        rhs=[0.0]
    )
    prob.linear_constraints.add(
        lin_expr=[[[f"x_{i}", f"n_{i}", f"e_{i}"], [-1.0, 2000.0, 2000.0]]],
        senses=["L"],
        rhs=[0.0]
    )

# No supero los limites de produccion en el mes i, segun el turno
for i in Rango_meses:
    prob.linear_constraints.add(
        lin_expr=[[[f"x_{i}", f"n_{i}", f"e_{i}"], [1.0, -5000.0, -7500.0]]],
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
prob.write("C:/Users/Usuario/Desktop/invop/2doRecu_modelo.lp")  # Exporta a un archivo .lp
print("\nModelo exportado como 'modelo_completo.lp'")
