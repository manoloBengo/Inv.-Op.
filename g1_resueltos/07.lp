\* 07: Maximizar ganancias a final de abril *\

Max
    - 300 Compro01 + 250 Vendo01 - 350 Compro02 + 400 Vendo02 
    - 400 Compro03 + 350 Vendo03 - 500 Compro04 + 550 Vendo04
    + 1000

Subject to
    EnDeposito01i <= 100
    EnDeposito02i <= 100
    EnDeposito03i <= 100
    EnDeposito04i <= 100

    EnDeposito01i + Compro01 <= 100
    EnDeposito02i + Compro02 <= 100
    EnDeposito03i + Compro03 <= 100
    EnDeposito04i + Compro04 <= 100

    EnDeposito01i = 50
    EnDeposito01i + Compro01 - Vendo01 - EnDeposito02i = 0 
    EnDeposito02i + Compro02 - Vendo02 - EnDeposito03i = 0 
    EnDeposito03i + Compro03 - Vendo03 - EnDeposito04i = 0 
    EnDeposito04i + Compro04 - Vendo04 >= 0 

    Dinero01i = 1000
    Dinero01i - 300 Compro01 >= 0
    Dinero02i - 350 Compro02 >= 0
    Dinero03i - 400 Compro03 >= 0
    Dinero04i - 500 Compro04 >= 0

    Dinero01i - 300 Compro01 + 250 Vendo01 - Dinero02i = 0
    Dinero02i - 350 Compro02 + 400 Vendo02 - Dinero03i = 0
    Dinero03i - 400 Compro03 + 350 Vendo03 - Dinero04i = 0
    Dinero04i - 500 Compro04 + 550 Vendo04 >= 0


    

Bounds
    0 <= Compro01
    0 <= Compro02
    0 <= Compro03
    0 <= Compro04

    0 <= Vendo01
    0 <= Vendo02
    0 <= Vendo03
    0 <= Vendo04

    0 <= EnDeposito01i <= 100
    0 <= EnDeposito02i <= 100
    0 <= EnDeposito03i <= 100
    0 <= EnDeposito04i <= 100

    0 <= Dinero01i
    0 <= Dinero02i
    0 <= Dinero03i
    0 <= Dinero04i

End