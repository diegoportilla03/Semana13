import math as mt

# a) Seno de 45 + coseno de pi
resultado_a = mt.sin(mt.radians(45)) + mt.cos(mt.pi)

# b) Raíz de euler elevado al cuadrado
resultado_b = mt.sqrt(mt.e ** 2)

# c) Redondear a 3 decimales la multiplicación entre pi y raíz de dos
resultado_c = round(mt.pi * mt.sqrt(2), 3)

print("a) Seno(45) + cos(pi) =", resultado_a)
print("b) √(e^2) =", resultado_b)
print("c) pi * √2 =", resultado_c)
