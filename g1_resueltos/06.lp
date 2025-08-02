\* 06: Minimizar costo satisfaciendo las necesidades del banco *\

Min
    7200 CjFullTotales + 1500 CjPartTotales

Subject to
    CjFull09 + CjPart_09_10_11 >= 4
    CjFull10 + CjPart_09_10_11 + CjPart_10_11_12 >= 3
    CjFull11 + CjPart_09_10_11 + CjPart_10_11_12 + CjPart_11_12_13 >= 4
    CjFull12 + CjPart_10_11_12 + CjPart_11_12_13 + CjPart_12_13_14 >= 6
    CjFull13 + CjPart_11_12_13 + CjPart_12_13_14 + CjPart_13_14_15 >= 5
    CjFull14 + CjPart_12_13_14 + CjPart_13_14_15 + CjPart_14_15_16 >= 6
    CjFull15 + CjPart_13_14_15 + CjPart_14_15_16 + CjPart_15_16_17 >= 8
    CjFull16 + CjPart_14_15_16 + CjPart_15_16_17 >= 8
    CjFull17 + CjPart_15_16_17 >= 7

    CjFullTotales - CjFull09 = 0
    CjFullTotales - CjFull10 = 0
    CjFullTotales - CjFull11 = 0
    CjFullTotales - CjFull12 - Almorzadores12 = 0
    CjFullTotales - CjFull13 - Almorzadores13 = 0
    CjFullTotales - CjFull14 = 0
    CjFullTotales - CjFull15 = 0
    CjFullTotales - CjFull16 = 0
    CjFullTotales - CjFull17 = 0

    Almorzadores12 + Almorzadores13 - CjFullTotales = 0

    CjPartTotales - CjPart_09_10_11 - CjPart_10_11_12 
    - CjPart_11_12_13 - CjPart_12_13_14 - CjPart_13_14_15 
    - CjPart_14_15_16 - CjPart_15_16_17 = 0

    CjPartTotales >= 0
    CjFullTotales >= 0
    CjPartTotales <= 5


Bounds
    0 <= CjFullTotales
    0 <= CjPartTotales <= 5

    0 <= CjFull09
    0 <= CjFull10
    0 <= CjFull11
    0 <= CjFull12
    0 <= CjFull13
    0 <= CjFull14
    0 <= CjFull15
    0 <= CjFull16
    0 <= CjFull17

    1 <= Almorzadores12
    1 <= Almorzadores13

    \* Modelo los trabajadores en los turnos posibles de la modalidad part-time *\
    0 <= CjPart_09_10_11
    0 <= CjPart_10_11_12
    0 <= CjPart_11_12_13
    0 <= CjPart_12_13_14
    0 <= CjPart_13_14_15
    0 <= CjPart_14_15_16
    0 <= CjPart_15_16_17

General
    CjFullTotales
    CjPartTotales
    CjFull09
    CjFull10
    CjFull11
    CjFull12
    CjFull13
    CjFull14
    CjFull15
    CjFull16
    CjFull17
    CjPart_09_10_11
    CjPart_10_11_12
    CjPart_11_12_13
    CjPart_12_13_14
    CjPart_13_14_15
    CjPart_14_15_16
    CjPart_15_16_17
    Almorzadores12
    Almorzadores13
End