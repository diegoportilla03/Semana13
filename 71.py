import sympy as sp

# Declarar variable simbólica
x = sp.Symbol('x')

# a) Ecuación: x^2 - 5x + 7 = 0
ec1 = sp.Eq(x**2 - 5*x + 7, 0)
sol1 = sp.solve(ec1, x)

# b) 7x^2 + 9x -7 = 8x^2 - 2x - 3
ec2 = sp.Eq(7*x**2 + 9*x - 7, 8*x**2 - 2*x - 3)
sol2 = sp.solve(ec2, x)

print("Solución de la ecuación a):", sol1)
print("Solución de la ecuación b):", sol2)
