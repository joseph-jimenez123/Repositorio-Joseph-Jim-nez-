#Empezamos utilzando un def para definir la función. 
def temperatura_promedio(temperatura_ciudades):  # aqui ya utilizamops el def para calcular el promedio de la temperatura de las ciudades 
    temperatura_promedio = {}

    for ciudad, temperatura in temperatura_ciudades.items():  #aqui usamos el for para recorrer cada ciudad y la lista de su temperatuira 
        promedio = sum(temperatura) / len(temperatura) # aqui calculamos el promedio de las temperatura por ciudad 
        temperatura_promedio[ciudad] = promedio

    return temperatura_promedio # la funcion devuelve los valores con el return

temperatura_ciudades = {
    "Santo Domingo": [30, 24, 35, 18, 21, 40, 29], # esta es la fuente de datos o la matriz 
    "Guayaquil": [32, 33, 20, 19, 37, 29, 30]
}

temperatura_promedio = temperatura_promedio(temperatura_ciudades)
print("La temperatura promedio por ciudad es:")
for ciudad, promedio in temperatura_promedio.items():
    print(f"{ciudad}: {promedio:.2f} Grados.")

    print("Gracias!") 