import numpy as np

rng = np.random.default_rng() #rng= random number generator
dados = rng.integers(1, 7, size=100) # Genera 100 números aleatorios entre 0 y 6 (simulando lanzamientos de un dado)
print(dados) # Imprime los 100 lanzamientos de dados generados
print(np.bincount(dados)[1:]) # Cuenta la cantidad de veces que aparece cada número del 1 al 6 en los dados