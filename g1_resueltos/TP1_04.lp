\* TP1: item 4 *\

\* Lo que producen las ciudades C1 y C2 *\
    \* Xa: cantidad de litros (en miles) producidos de combustible para aviones. *\
    \* Xv: cantidad de litros (en miles) producidos de combustible para vehiculos. *\
    \* Xk: cantidad de litros (en miles) producidos de kerosene. *\
Max
    5900 Xa + 2900 Xv + 1200 Xk

Subject to
    10 Xa + 5 Xv + 3 Xk <= 38000
    20 Xa + 10 Xv + 6 Xk <= 80000
    4 Xa <= 4000
    2 Xv <= 6000
    1 Xk <= 7000

Bounds
    0 <= Xa
    0 <= Xv 
    0 <= Xk

End