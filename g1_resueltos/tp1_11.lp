Maximize
  12000 Xa + 7000 Xv + 3500 Xk + (Pg - 4000) Xg
  - 410 Xra - 50 Xfa - 250 Xea
  - 600 Xrv - 60 Xfv - 250 Xev
  -  500 Xrk - 66.666 Xfk - 400 Xek
  - 1025 Xrg - 125 Xfg - 266.66 Xeg


Subject To
  c1: Xra + Xrv + Xrk + Xrg <= 38000
  c2: Xfa + Xfv + Xfk + Xfg <= 80000
  c3: Xea <= 4000
  c4: Xev <= 6000
  c5: Xek + Xeg <= 7000
  c6: 10 Xa - Xra <= 0
  c7: 20 Xa - Xfa <= 0
  c8: 4 Xa - Xea <= 0
  c9: 5 Xv - Xrv <= 0
  c10: 10 Xv - Xfv <= 0
  c11: 2 Xv - Xev <= 0
  c12: 3 Xk - Xrk <= 0
  c13: 6 Xk - Xfk <= 0
  c14: Xk - Xek <= 0
  c15: 4 Xg - Xrg <= 0
  c16: 8 Xg - Xfg <= 0
  c17: 1.5 Xg - Xeg <= 0


Bounds
  Xa >= 0
  Xv >= 0
  Xk >= 0
  Xra >= 0
  Xrv >= 0
  Xrk >= 0
  Xfa >= 0
  Xfv >= 0
  Xfk >= 0
  Xea >= 0
  Xev >= 0
  Xek >= 0
  Xg >= 0
  Xrg >= 0
  Xfg >= 0
  Xeg >= 0
End