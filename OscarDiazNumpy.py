import numpy as np
print("Practica precios tienda")
precios = np.array([10,25,4,60,15])
descuento = precios * 0.9                  
print(f"el precio con descuento es {descuento}")       
print("")
caros = (precios > 20).sum()                
print(f"hay{caros} con productos de más de 20")    
print("")       


print("Practica edades")
print("")
edades = np.array([19, 20, 22, 19, 21, 25, 20])

#edad media con 1 decimal
print("Edad media:", round(np.mean(edades), 1))           
#edad mas alta
print("Edad mas alta:", np.max(edades))                     
#edad más baja
print("Edad mas baja:", np.min(edades))                     
#cuántos tienen 20 o más
print("Tienen 20 o más:", np.sum(edades >= 20))         
print("")
print("Practica pasos diarios")
print("")
pasos = np.array([5000, 8200, 3100, 10500, 7000, 12000, 4500])

#total pasos
print("Total pasos son:", np.sum(pasos))
#dias que supero 7000 pasos
print("Dias que supero 7000 pasos:", np.sum(pasos > 7000))
print("")


print("Practica lanzamiento de monedas")
print("")
rng = np.random.default_rng(42) 
monedas = rng.integers(0, 2, size=100)            # 100 lanzamientos: 0 = cara, 1 = cruz

caras = (monedas == 0).sum()                      # cuento cuántos 0 hay
cruces = (monedas == 1).sum()                     # cuento cuántos 1 hay

print("Salen", caras, "caras")                            # muestro las caras
print("Salen", cruces, "cruces")                          # muestro las cruces
print("")

print("Practica conversion de km a millas")
print("")
km = np.array([5, 10, 21, 42])            # distancias en kilómetros
millas = np.round(km * 0.621, 1)          # paso a millas y redondeo a 1 decimal

print(f"Las distancias en millas son {millas}")  