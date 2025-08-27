def analizar_finanzas(**kwargs):
    
    # Sumamos todos los valores ingresos positivos y gastos negativos
    balance = sum(kwargs.values())
    
    # Mostramos el balance final
    print(f"El Balance final es: ${balance}")


analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)
