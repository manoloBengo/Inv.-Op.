\* 04: Maximizar los  beneficios mensuales de Sunco *\

\* MI INTERPRETACION FUE: trabajo con packs de 1000 *\

Max
    60 BarrilesCombus_Nm + 40 BarrilesAceite_Nm 
    + 130 BarrilesCombus_Fr + 90 BarrilesAceite_Fr 
    - 40 BarrilesTotal

Subject to
    produccionCombus: BarrilesCombus_Nm + BarrilesCombus_Fr - 0.5 BarrilesTotal = 0
    produccionAceite: BarrilesAceite_Nm + BarrilesAceite_Fr - 0.5 BarrilesTotal = 0
    tiempoFrTotal: BarrilesCombus_Fr + 0.75 BarrilesAceite_Fr <= 160
    limitePetroleo: BarrilesTotal <= 400

Bounds
    \* Cotas para los barriles comprados *\
    BarrilesTotal >= 0
    BarrilesCombus_Nm >= 0
    BarrilesCombus_Fr >= 0
    BarrilesAceite_Nm >= 0
    BarrilesAceite_Fr >= 0

End