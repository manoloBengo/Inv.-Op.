\* TP1: item 4 *\

Max
    90 C1_I1 + 15 C1_I2 + 
    108 C2_I1 + 126 C2_I2 +  
    15 I1_B1 + 24 I1_B2 +
    27 I2_B1 + 18 I2_B2 +
    40 C1_I1 + 40 C2_I1 + 
    30 C1_I2 + 30 C2_I2

Subject to
    \* Lo que producen las ciudades C1 y C2 *\
    C1_I1 + C1_I2 = 500
    C2_I1 + C2_I2 = 400

    \* Lo que llega a los incineradores I1 e I2 *\
    C1_I1 + C2_I1 <= 500
    C1_I2 + C2_I2 <= 500

    \* Lo que llega a I1 e I2 es igual a lo que sale de ellos (0.2) *\
    0.2 C1_I1 + 0.2 C2_I1 - I1_B1 - I1_B2 = 0
    0.2 C1_I2 + 0.2 C2_I2 - I2_B1 - I2_B2 = 0

    \* Lo que llega a los basurales B1 y B2 *\
    0.2 I1_B1 + 0.2 I2_B1 <= 200
    0.2 I1_B2 + 0.2 I2_B2 <= 200
    I1_B1 + I2_B1 - 0.2 C1_I1 - 0.2 C2_I1 - 0.2 C1_I2 - 0.2 C2_I2 + I1_B2 + I2_B2 = 0
    I1_B2 + I2_B2 - 0.2 C1_I1 - 0.2 C2_I1 - 0.2 C1_I2 - 0.2 C2_I2 + I1_B1 + I2_B1 = 0


Bounds
    0 <= C1_I1
    0 <= C1_I2 
    0 <= C2_I1
    0 <= C2_I2  
    0 <= I1_B1
    0 <= I1_B2
    0 <= I2_B1
    0 <= I2_B2

End