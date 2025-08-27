def analizar_encuestas(encuestas):
    
    frecuencias = {}

    # Recorrer cada pregunta y sus respuestas
    for pregunta, respuestas in encuestas.items():
        
        frecuencia = {}  # Diccionario para contar respuestas por pregunta

        # Contar cada respuesta
        for respuesta in respuestas:
            if respuesta in frecuencia:
                frecuencia[respuesta] += 1
            else:
                frecuencia[respuesta] = 1

        # Asociar la frecuencia al resultado final
        frecuencias[pregunta] = frecuencia

    return frecuencias


encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}


resultado = analizar_encuestas(encuestas)
print(resultado)
