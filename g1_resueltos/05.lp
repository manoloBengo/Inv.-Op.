\* 05: Maximizar produccion *\

Max
    20000 VentaAno1Tipo1 + 20000 VentaAno2Tipo1 + 20000 VentaAno3Tipo1
  + 17000 VentaAno1Tipo2 + 17000 VentaAno2Tipo2 + 17000 VentaAno3Tipo2
  - 15000 ProdAno1Tipo1 - 15000 ProdAno2Tipo1 - 15000 ProdAno3Tipo1
  - 14000 ProdAno1Tipo2 - 14000 ProdAno2Tipo2 - 14000 ProdAno3Tipo2

Subject to
    polucionAno1: 15 VentaAno1Tipo1 + 5 VentaAno1Tipo2 - 10 VentaAno1Tipo1 - 10 VentaAno1Tipo2 <= 0
    polucionAno1: 15 VentaAno2Tipo1 + 5 VentaAno2Tipo2 - 10 VentaAno2Tipo1 - 10 VentaAno2Tipo2 <= 0
    polucionAno1: 15 VentaAno3Tipo1 + 5 VentaAno3Tipo2 - 10 VentaAno3Tipo1 - 10 VentaAno3Tipo2 <= 0
    
    VentaAno1Tipo1 - ProdAno1Tipo1 <= 0
    VentaAno1Tipo2 - ProdAno1Tipo2 <= 0

    VentaAno2Tipo1 - ProdAno1Tipo1 - ProdAno2Tipo1 <= 0
    VentaAno2Tipo2 - ProdAno1Tipo2 - ProdAno2Tipo2 <= 0

    VentaAno3Tipo1 - ProdAno2Tipo1 - ProdAno3Tipo1 <= 0
    VentaAno3Tipo2 - ProdAno2Tipo2 - ProdAno3Tipo2 <= 0
    
    ProdAno1Tipo1 + ProdAno1Tipo2 <= 320
    ProdAno2Tipo1 + ProdAno2Tipo2 <= 320
    ProdAno3Tipo1 + ProdAno3Tipo2 <= 320

    VentaAno1Tipo1 + VentaAno2Tipo1 + VentaAno3Tipo1 - ProdAno1Tipo1 - ProdAno2Tipo1 - ProdAno3Tipo1 <= 0
    VentaAno1Tipo2 + VentaAno2Tipo2 + VentaAno3Tipo2 - ProdAno1Tipo2 - ProdAno2Tipo2 - ProdAno3Tipo2 <= 0

Bounds
    \* Cotas para las camionetas fabricadas *\
    ProdAno1Tipo1 >= 0
    ProdAno2Tipo1 >= 0
    ProdAno3Tipo1 >= 0
    ProdAno1Tipo2 >= 0
    ProdAno2Tipo2 >= 0
    ProdAno3Tipo2 >= 0

    0 <= VentaAno1Tipo1 <= 100
    0 <= VentaAno2Tipo1 <= 200
    0 <= VentaAno3Tipo1 <= 300
    0 <= VentaAno1Tipo2 <= 200
    0 <= VentaAno2Tipo2 <= 100
    0 <= VentaAno3Tipo2 <= 150

End