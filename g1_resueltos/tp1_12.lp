Maximize
  5900 Xa + 2900 Xv + 1200 Xk
Subject To
  c1: Xra + Xrv + Xrk <= 38000
  c2: Xfa + Xfv + Xfk <= 80000
  c3: Xea <= 4000
  c4: Xev <= 6000
  c5: Xek <= 7000
  c6: Xa - 0.1 Xra <= 0
  c7: Xa - 0.05 Xfa <= 0
  c8: Xa - 0.25 Xea <= 0
  c9: Xv - 0.2 Xrv <= 0
  c10: Xv - 0.1 Xfv <= 0
  c11: Xv - 0.5 Xev <= 0
  c12: 3 Xk - Xrk <= 0
  c13: 6 Xk - Xfk <= 0
  c14: Xk - 1 Xek <= 0

  c15: 5 Xa + 3 Xv + 2 Xk <= 20000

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
End