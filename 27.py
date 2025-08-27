def estadisticas_ventas(ventas):
    
    # Sumar todos los elementos de la lista
    total = sum(ventas)
    
    # Calcular el promedio dividiendo el total entre la cantidad de meses
    promedio = total / len(ventas)
    
    # Buscamos el índice del valor máximo
    mes_mayor_venta = ventas.index(max(ventas)) + 1  # +1 para que enero sea mes 1 y no 0
    
    # Devolver los resultados en un diccionario
    estadisticas = {
        "total": total,
        "promedio_mensual": promedio,
        "mes_mayor_venta": mes_mayor_venta
    }

    return estadisticas


ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]

resultado = estadisticas_ventas(ventas_mensuales)

print(resultado)
