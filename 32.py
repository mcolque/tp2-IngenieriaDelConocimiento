def simular_ventas(*args):
    
    total_ingresos = 0 # Acumulador 

    # Recorrer cada tupla recibida
    for venta in args:
        producto, cantidad, precio_unitario = venta
        ingreso = cantidad * precio_unitario # Calcular el ingreso de esa venta
        total_ingresos += ingreso # Sumar al total

    return total_ingresos


total_ingresos = simular_ventas(
    ("Producto A", 10, 15.0),
    ("Producto B", 5, 25.0),
    ("Producto C", 3, 50.0)
)

print(f"Total de ingresos: ${total_ingresos}")
