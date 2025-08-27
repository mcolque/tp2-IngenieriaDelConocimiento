def actualizar_inventario(inventario, ventas):
    
    inventario_actualizado = []

    # Recorrer los índices de las listas
    for i in range(len(inventario)):

        # Restar la cantidad vendida del inventario original
        cantidad_restante = inventario[i] - ventas[i] 
        # Agregar la cantidad restante a la nueva lista
        inventario_actualizado.append(cantidad_restante)
    
    return inventario_actualizado



# Arrays
inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]

# Llamar a la función y enviar el inventario y ventas para actualizar el mismo
nuevo_inventario = actualizar_inventario(inventario, ventas)

print(nuevo_inventario)
