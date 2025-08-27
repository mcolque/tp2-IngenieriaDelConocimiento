def calcular_ranking(estudiantes):
    promedios = {}  # Diccionario para guardar el promedio

    # Recorrer cada estudiante
    for id_estudiante, materias in estudiantes.items():
        todas_las_notas = []  # Lista para guardar todas las notas

        # Recorrer cada materia del estudiante
        for notas in materias.values():
            todas_las_notas.extend(notas) # Agregar las notas a la lista

        # Calcular el promedio general
        promedio = sum(todas_las_notas) / len(todas_las_notas)
        promedios[id_estudiante] = promedio

    # Ordenar los estudiantes por su promedio de mayor a menor
    ranking = sorted(promedios.items(), key=lambda x: x[1], reverse=True)

    return ranking


estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}

ranking = calcular_ranking(estudiantes)

print("Ranking de estudiantes por promedio general:")
for puesto, (id_estudiante, promedio) in enumerate(ranking, start=1):
    print(f"{puesto}. Estudiante ID {id_estudiante} - Promedio: {promedio:.2f}")
