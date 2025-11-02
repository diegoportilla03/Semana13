import os

carpeta = input("Ingresa el nombre de la carpeta: ")

if os.path.isdir(carpeta):
    archivos = os.listdir(carpeta)
    csv_files = sorted([a for a in archivos if a.endswith(".csv")])
    print("Archivos CSV encontrados:")
    for archivo in csv_files:
        print(archivo)
else:
    print("La carpeta no existe.")
