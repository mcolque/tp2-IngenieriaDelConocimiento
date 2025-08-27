def analisis_temperaturas(temperaturas):

    # len cuenta cuántos elementos hay en la lista
    temperatura_media = sum(temperaturas) / len(temperaturas) # Temperatura media
    temperatura_maxima = max(temperaturas) # Temperatura máxima
    temperatura_minima = min(temperaturas) # Temperatura mínima
    
    return temperatura_media, temperatura_maxima, temperatura_minima


temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

temperatura_media, temperatura_maxima, temperatura_minima = analisis_temperaturas(temperaturas)

print("Temperatura media:", temperatura_media)
print("Temperatura máxima:", temperatura_maxima)
print("Temperatura mínima:", temperatura_minima)