def calcular_promedio(*args):
    suma = sum(args)
    cantidad = len(args)
    promedio = suma / cantidad
    return promedio

# Llamo a la función con varias args
resultado = calcular_promedio(85, 90, 78, 92)
print("Promedio:", resultado)