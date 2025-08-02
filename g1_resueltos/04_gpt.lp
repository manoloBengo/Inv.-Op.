\ 04: Maximizar los beneficios mensuales de Sunco \

Maximize
    60  BarrilesCombus_Nm + 40  BarrilesAceite_Nm 
    + 130  BarrilesCombus_Fr + 90  BarrilesAceite_Fr 
    - 40  BarrilesTotal

Subject To
    \ Relación entre petróleo comprado y productos destilados \
    ProduccionCombus: BarrilesCombus_Nm + BarrilesCombus_Fr = 0.5  BarrilesTotal
    ProduccionAceite: BarrilesAceite_Nm + BarrilesAceite_Fr = 0.5  BarrilesTotal

    \ Restricción de tiempo del fraccionador catalítico \
    TiempoFraccionador: 1  BarrilesCombus_Fr + 0.75  BarrilesAceite_Fr <= 160

    \ Límite de compra de petróleo \
    LimitePetróleo: BarrilesTotal <= 400

Bounds
    \ Variables no pueden ser negativas \
    BarrilesTotal >= 0
    BarrilesCombus_Nm >= 0
    BarrilesCombus_Fr >= 0
    BarrilesAceite_Nm >= 0
    BarrilesAceite_Fr >= 0

End

