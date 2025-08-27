def empleados_por_salario(empleados, salario_minimo):
    
    empleados_filtrados = {}

    for id_empleado in empleados:
        nombre, edad, salario = empleados[id_empleado]
        
        if salario > salario_minimo:
            empleados_filtrados[id_empleado] = (nombre, edad, salario)

    return empleados_filtrados


empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}

salario_minimo = 3000

resultado = empleados_por_salario(empleados, salario_minimo)

print(resultado)