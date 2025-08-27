def registro_empleado(nombre, edad, salario, **kwargs):
    
    # Crear el diccionario con los datos obligatorios
    empleado = {
        "nombre": nombre,
        "edad": edad,
        "salario": salario
    }
    
    # Agregar los datos adicionales al diccionario
    for clave, valor in kwargs.items():
        empleado[clave] = valor
    
    return empleado


# Llamar a la función y enviar los datos obligatorios y adicionales del empleado
informacion_empleado = registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789")

print(informacion_empleado)
