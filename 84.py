try:
    nombre_archivo = input("Ingresa el nombre del archivo: ")

    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.read(5)  # Leer primeros 5 caracteres

        if len(contenido) < 5:
            raise ValueError("El archivo tiene menos de 5 caracteres.")

        numero = int(contenido)  # Convertir a entero
        print("Los primeros 5 caracteres convertidos a entero son:", numero)

except FileNotFoundError:
    print("Error: El archivo no existe.")
except ValueError as e:
    print("Error:", e)
except Exception:
    print("Ocurrió un error desconocido.")
