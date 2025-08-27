def analizar_tendencias(hashtags, tendencias, umbral=100):
    
      # Crear una lista vacía para guardar los hashtags que superan el umbral
    hashtags_frecuentes = []

    for hashtag, frecuencia in tendencias:

        # Si la frecuencia es mayor al umbral y si el hashtag está en la lista de hashtags
        if frecuencia > umbral and hashtag in hashtags:
            # Si cumple la condición lo agregamos a la lista de hashtags frecuentes
            hashtags_frecuentes.append(hashtag)

    return hashtags_frecuentes


# Lista de hashtags observados en redes sociales
hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
# Lista de tuplas con hashtag y su frecuencia
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

# Llamar a la función con umbral 100
resultado = analizar_tendencias(hashtags, tendencias, umbral=100)

print(resultado)
