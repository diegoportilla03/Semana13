import pandas as pd

# Crear los datos
datos = {
    "Producto": ["bimbo", "alpura", "suavitel", "pachoncito"],
    "Precio": [45, 27, 72, 103],
    "Cantidad": [400, 350, 273, 321]
}

# Crear DataFrame
df = pd.DataFrame(datos)

# Mostrar estadísticas
print(df)
print("\nEstadísticas descriptivas:")
print(df.describe())
