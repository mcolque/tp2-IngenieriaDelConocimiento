def calcular_promedios(notas_estudiantes):
    
    promedios = {} # Diccionario para guardar los resultados
    
    # Recorrer cada tupla en la lista
    for nombre, calificaciones in notas_estudiantes:
        # Calcular el promedio sumando y dividiendo por la cantidad de notas
        promedio = sum(calificaciones) / len(calificaciones)
        
        # Guardar el promedio en el diccionario con el nombre como clave
        promedios[nombre] = promedio
    
    return promedios


notas_estudiantes = [
    ("Ana", [85, 90, 78]),
    ("Luis", [88, 92, 80]),
    ("María", [75, 85, 70])
]

promedios = calcular_promedios(notas_estudiantes)

print(promedios)
