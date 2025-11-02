try:
    frase = input("Escribe una frase para agregar al archivo: ")

    # Abrimos el archivo en modo 'a' (append)
    with open("registro.txt", "a") as archivo:
        archivo.write(frase + "\n")  # Agrega salto de línea automático

    print("Frase agregada correctamente a 'registro.txt'.")

except Exception as e:
    print("Ocurrió un error al escribir en el archivo:", e)
