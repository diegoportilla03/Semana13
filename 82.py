try:
    # Abrimos los dos archivos fuente
    with open("a.txt", "r") as a, open("b.txt", "r") as b:
        contenido_a = a.read()
        contenido_b = b.read()

    # Escribimos el contenido combinado
    with open("combinado.txt", "w") as combinado:
        combinado.write(contenido_a + "\n" + contenido_b)

    print("Los archivos se combinaron correctamente en 'combinado.txt'.")

except FileNotFoundError:
    print("Uno de los archivos ('a.txt' o 'b.txt') no existe.")
except Exception as e:
    print("Ocurrió un error:", e)
