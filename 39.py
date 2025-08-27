def simular_mercado(precios_diarios, operaciones):
    beneficio_total = 0 # Acumular la ganancia o pérdida total
    acciones = 0 # Contador de acciones
    
    # Recorrer la lista de operaciones
    for operacion, dia in operaciones:
        precio = precios_diarios[dia] # Obtener el precio de la acción en ese día
        
        if operacion == "compra":
            beneficio_total -= precio # Restar el precio porque compramos
            acciones += 1 # Aumentar el número de acciones en mano
        
        elif operacion == "venta" and acciones > 0:
            beneficio_total += precio  # Sumar el precio porque vendemos
            acciones -= 1 # Restar acciones
        
        else:
            return "Error: No se pueden vender acciones si no se ha realizado una compra previa."
    
    return beneficio_total

# Datos iniciales
precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]

# Llamar a la función
resultado = simular_mercado(precios_diarios, operaciones)

print("Beneficio o pérdida total:", resultado)
