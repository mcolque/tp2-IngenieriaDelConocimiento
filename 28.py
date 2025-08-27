def libros_recientes(biblioteca):
    
    libros_post_2000 = []  # Lista para guardar títulos que cumplen la condición
    
    # Recorrer cada libro en el diccionario
    for titulo, libro_anio in biblioteca.items():
        
        # Verificar si el año de publicación es mayor a 2000
        if libro_anio["año"] > 2000:
            libros_post_2000.append(titulo) # Agregar el título a la lista
    
    return libros_post_2000 


# Diccionario de libros
biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}

# Llamar a la función
libros_publicados_despues_2000 = libros_recientes(biblioteca)

print(libros_publicados_despues_2000)
