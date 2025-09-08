# Whiteboard
# Paso 1: Crear la matriz 3D
# Suponemos 2 ciudades, 7 días y 4 semanas para el ejemplo
# Se puede inicializar con valores de ejemplo o pedirlos al usuario

# [ciudad][semana][dia]
temperaturas = [
    [  # Ciudad 1
        [15, 18, 20, 19, 22, 21, 17],  # Semana 1
        [16, 19, 21, 20, 23, 22, 18],  # Semana 2
        [17, 20, 22, 21, 24, 23, 19],  # Semana 3
        [18, 21, 23, 22, 25, 24, 20]   # Semana 4
    ],
    [  # Ciudad 2
        [25, 28, 30, 29, 32, 31, 27],  # Semana 1
        [26, 29, 31, 30, 33, 32, 28],  # Semana 2
        [27, 30, 32, 31, 34, 33, 29],  # Semana 3
        [28, 31, 33, 32, 35, 34, 30]   # Semana 4
    ]
]

# Paso 3 y 4: Calcular y mostrar promedios usando bucles anidados
num_ciudades = len(temperaturas)
num_semanas = len(temperaturas[0])
num_dias = len(temperaturas[0][0])

for i in range(num_ciudades):
    print(f"--- Promedios para la Ciudad {i+1} ---")
    for j in range(num_semanas):
        # sum() suma todos los elementos de la lista
        # len() cuenta los elementos de la lista
        promedio_semana = sum(temperaturas[i][j]) / num_dias
        print(f"Semana {j+1}: {promedio_semana:.2f}°C")
    print("\n")