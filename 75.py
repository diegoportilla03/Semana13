import sys

try:
    if len(sys.argv) != 3:
        raise ValueError("Debes ingresar el nombre del archivo y un número entero")

    archivo = sys.argv[1]
    n = int(sys.argv[2])

    with open(archivo, "r") as f:
        for i, linea in enumerate(f):
            if i >= n:
                break
            print(linea.strip())

except FileNotFoundError:
    print("El archivo no existe.")
except ValueError:
    print("El número ingresado no es válido.")
