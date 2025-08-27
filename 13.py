def promedio_calificaciones(estudiantes, matricula):

    # La matricula existe en el diccionario
    if matricula in estudiantes:
        calificaciones = estudiantes[matricula]["calificaciones"]
        
        suma = 0
        cantidad = 0
        
        # Recorrer cada materia dentro del diccionario de calificaciones
        for materia in calificaciones:
            suma = suma + calificaciones[materia]
            cantidad = cantidad + 1
        
        promedio = suma / cantidad
        return promedio
    else:
        return None


estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
}

matricula_ingresada = int(input("Ingresa el número de matrícula del estudiante: "))

resultado = promedio_calificaciones(estudiantes, matricula_ingresada)

# Si el resultado no es vacío o no es nulo
if resultado is not None:
    print("El promedio de calificaciones es:", resultado)
else:
    print("No se encontró un estudiante con esa matrícula.")
