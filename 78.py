try:
    with open("datos.txt", "r") as archivo:
        texto = archivo.read()
        lineas = texto.splitlines()
        palabras = texto.split()
        caracteres = len(texto)

        print("Líneas:", len(lineas))
        print("Palabras:", len(palabras))
        print("Caracteres:", caracteres)
except FileNotFoundError:
    print("El archivo 'datos.txt' no existe.")
