\* 03: Maximizar ganancias de las inversiones *\

\* MI INTERPRETACION FUE: en el ano 1, pueden usar 40 millones; en el 2, 20 millones *\

Max
    13 i1a + 16 i2a + 16 i3a + 14 i4a + 39 i5a - 40

Subject to
    restrTotalAno1: 11 i1a + 53 i2a + 5 i3a + 5 i4a + 29 i5a <= 40
    restrTotalAno2: 3 i1a + 6 i2a + 5 i3a + 1 i4a + 34 i5a <= 20

Bounds
    \* Cotas para los porcentajes de inversion *\
    i1a >= 0  \* Porcentaje de inversion en el emprendimiento 1 *\
    i2a >= 0  \* Porcentaje de inversion en el emprendimiento 2 *\
    i3a >= 0  \* Porcentaje de inversion en el emprendimiento 3 *\
    i4a >= 0  \* Porcentaje de inversion en el emprendimiento 4 *\
    i5a >= 0  \* Porcentaje de inversion en el emprendimiento 5 *\

    i1a <= 1  \* Porcentaje de inversion en el emprendimiento 1 *\
    i2a <= 1  \* Porcentaje de inversion en el emprendimiento 2 *\
    i3a <= 1  \* Porcentaje de inversion en el emprendimiento 3 *\
    i4a <= 1  \* Porcentaje de inversion en el emprendimiento 4 *\
    i5a <= 1  \* Porcentaje de inversion en el emprendimiento 5 *\

End