try:
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    carrera = input("Carrera: ")

    with open("perfil.txt", "w") as archivo:
        archivo.write(f"{nombre}\n{edad}\n{carrera}\n")

    print("Datos guardados en 'perfil.txt'")
except Exception as e:
    print("Ocurrió un error:", e)
