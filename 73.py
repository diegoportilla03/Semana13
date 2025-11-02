import numpy as np
from scipy.integrate import quad
# Definir la función
def f(x):
    return np.sin(x**2)

# Calcular la integral de 0 a 2
resultado, error = quad(f, 0, 2)

print("Valor de la integral =", round(resultado, 5))
print("Margen de error estimado =", error)
