try:
    with open("origen.txt", "r") as origen:
        contenido = origen.read()

    with open("copia.txt", "w") as copia:
        copia.write(contenido)

    print("Archivo copiado exitosamente.")
except FileNotFoundError:
    print("El archivo de origen no existe.")
