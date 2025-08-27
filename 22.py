def calcular_precio_total(paquetes):
    
    resultado_final = {}
    for destino, precio_por_dia, duracion in paquetes:
        precio_total = precio_por_dia * duracion
        resultado_final[destino] = precio_total
    return resultado_final

# Lista de paquetes turísticos (tuplas)
paquetes = [
    ("Paris", 200, 5),
    ("Roma", 150, 4),
    ("Londres", 180, 3)
]

# Llamar a la función y enviar los paquetes
precios = calcular_precio_total(paquetes)

# Mostrar el diccionario resultante
print(precios)
