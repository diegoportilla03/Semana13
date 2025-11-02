try:
    with open("numeros.txt", "r") as archivo:
        lineas = archivo.readlines()

    numeros = []
    for linea in lineas:
        try:
            num = float(linea.strip())
            numeros.append(num)
        except ValueError:
            print(f"Advertencia: '{linea.strip()}' no es un número válido y se omitirá.")

    if len(numeros) == 0:
        raise ZeroDivisionError("No hay números válidos para calcular el promedio.")

    promedio = sum(numeros) / len(numeros)
    print("El promedio de los números es:", promedio)

except FileNotFoundError:
    print("El archivo 'numeros.txt' no existe.")
except ZeroDivisionError as e:
    print(e)
except Exception as e:
    print("Ocurrió un error inesperado:", e)
