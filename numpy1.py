import numpy as np

notas = np.array([3.5, 7.0, 8.5, 9.0, 10.0])

print(notas)
print(type(notas))


print(np.arange(0, 100, 5))

print(np.linspace(0, 100, 10))

print(np.random.rand(5)) # 5 numeros aleatorios entre 0 y 1
print(np.random.randint(0, 100, 10)) # 10 numeros aleatorios enteros entre 0 y 100

print(np.zeros((3, 4))) # Matriz de ceros de 3x4


print("media de notas:", notas.mean()) # Promedio de las notas
print(notas.std()) # Desviación estándar de las notas
print(notas.min()) # Valor mínimo de las notas
print(notas.max()) # Valor máximo de las notas
print(notas.sum()) # Suma de las notas  

print(notas >= 7) # Booleano indicando si cada nota es mayor o igual a 7
print(notas[notas >= 7]) # Notas mayores o iguales a 7

print((notas >= 7).sum()) # Cantidad de notas mayores o iguales a 7
print((notas < 7).sum()) # Cantidad de notas menores a 7

print(np.where(notas >= 5, "Aprobado", "Suspenso")) # Indica si cada nota es aprobada o suspendida