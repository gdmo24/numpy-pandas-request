import numpy as np

#quiero temperaturas de tres dias desde las 8 am hasta las 14 pm    
temperaturas = np.array([
    [22.5, 25.0, 19.5, 30.0, 18.0, 21.0, 23.5],  # Día 1: 8 am a 14 pm
    [20.0, 21.5, 22.0, 19.0, 18.5, 20.5, 21.0],  # Día 2: 8 am a 14 pm
    [19.5, 20.0, 21.0, 22.5, 23.0, 21.5, 20.0]   # Día 3: 8 am a 14 pm
])

print(temperaturas.shape) # Imprime la forma de la matriz de temperaturas
print(temperaturas[2, -1:]) # Imprime la última temperatura del día 3
print(temperaturas[:, 1]) # Imprime la temperatura de las 9 am de todos los días
print(temperaturas[1, :]) # Imprime todas las temperaturas del día 2
print(temperaturas.mean(axis=1)) # Imprime la media de temperaturas por día
print(temperaturas.mean(axis=0)) # Imprime la media de temperaturas por hora