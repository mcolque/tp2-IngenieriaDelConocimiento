def optimizar_rutas(rutas, distancias_max):
    
    rutas_optimizadas = []

    # Recorrer cada ruta junto con su distancia máxima permitida
    for i in range(len(rutas)):

        # Si la distancia de la ruta es menor o igual a la distancia máxima permitida añadimos
        if rutas[i][2] <= distancias_max[i]:
            rutas_optimizadas.append(rutas[i])

    return rutas_optimizadas


# Lista de rutas con sus respectivas distancias
rutas = [
    ("Madrid", "Barcelona", 620),
    ("Madrid", "Valencia", 350),
    ("Barcelona", "Valencia", 350)
]

# Lista con las distancias máximas permitidas
distancias_max = [600, 400, 500]

# Llamar a la función
rutas_optimas = optimizar_rutas(rutas, distancias_max)


print("Rutas optimizadas:")
for ruta in rutas_optimas:
    print(ruta)
