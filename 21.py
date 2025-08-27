def ordenar_por_puntuacion(lista):
    
    # Copiar la lista original
    lista_ordenada = lista[:]

    # Recorrer cada elemento
    for i in range(len(lista_ordenada)):
        # Comparar con los siguientes elementos
        for j in range(i + 1, len(lista_ordenada)):
            # Si la puntuación en j es mayor que en i los intercambiamos
            if lista_ordenada[j][1] > lista_ordenada[i][1]:
                guardar_valor = lista_ordenada[i]
                lista_ordenada[i] = lista_ordenada[j]
                lista_ordenada[j] = guardar_valor

    return lista_ordenada



puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]

# Llamar a la función y enviar las puntuaciones
resultado = ordenar_por_puntuacion(puntuaciones)

# Mostrar el resultado
print(resultado)
