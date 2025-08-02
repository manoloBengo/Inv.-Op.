\* 01: Maximizar beneficio (sin tener cuenta el coste) *\

Max
    40 M1 + 10 M2

Subject to
    hsEstructura: 4.0 M1 + 2.0 M2 <= 1600
    hsAlambrado:  2.5 M1 + 1.0 M2 <= 1200
    hsEnsamblado: 4.5 M1 + 1.5 M2 <= 1600
    

Bounds
    M1 >= 0  \* Cantidad de maquinas 1 producidas *\
    M2 >= 0  \* Cantidad de maquinas 2 producidas *\

End