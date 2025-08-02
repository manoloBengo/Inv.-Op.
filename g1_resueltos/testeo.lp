\* Minimizar el tiempo total de trabajo asignando tareas a empleados *\

Minimize
  13 x11 + 16 x12 + 12 x13 + 11 x14
+ 15 x21 + 14 x22 + 13 x23 + 12 x24
+ 13 x31 + 14 x32 + 15 x33 + 13 x34
+ 14 x41 + 15 x42 + 14 x43 + 16 x44

Subject To
  \* Cada tarea es asignada a un solo empleado *\
  c1: x11 + x21 + x31 + x41 = 1
  c2: x12 + x22 + x32 + x42 = 1
  c3: x13 + x23 + x33 + x43 = 1
  c4: x14 + x24 + x34 + x44 = 1

  \* Cada empleado realiza una sola tarea *\
  c5: x11 + x12 + x13 + x14 = 1
  c6: x21 + x22 + x23 + x24 = 1
  c7: x31 + x32 + x33 + x34 = 1
  c8: x41 + x42 + x43 + x44 = 1

Bounds
  \* Las variables de decision son binarias *\
  0 <= x11 <= 1
  0 <= x12 <= 1
  0 <= x13 <= 1
  0 <= x14 <= 1
  0 <= x21 <= 1
  0 <= x22 <= 1
  0 <= x23 <= 1
  0 <= x24 <= 1
  0 <= x31 <= 1
  0 <= x32 <= 1
  0 <= x33 <= 1
  0 <= x34 <= 1
  0 <= x41 <= 1
  0 <= x42 <= 1
  0 <= x43 <= 1
  0 <= x44 <= 1

Binaries
  x11 x12 x13 x14
  x21 x22 x23 x24
  x31 x32 x33 x34
  x41 x42 x43 x44

End
