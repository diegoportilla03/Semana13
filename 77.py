try:
    with open("entrada.txt", "r") as archivo:
        for i, linea in enumerate(archivo, 1):
            print(f"Línea {i}: {linea.strip()}")
except FileNotFoundError:
    print("El archivo 'entrada.txt' no existe.")
