import pandas as pd

data = pd.read_csv("notas2ASIR.csv")

print(data.head(3)) # Imprime las primeras 3 filas del DataFrame

print(data.tail(3)) # Imprime las últimas 3 filas del DataFrame

print(data.shape) # Imprime la forma del DataFrame (filas, columnas)
data.info() #Imprime información general del DataFrame

print(data.describe()) # Imprime estadísticas descriptivas del DataFrame