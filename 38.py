# Diccionario global de suscripciones
suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}


def actualizar_suscripcion(usuario, suscripcion, **kwargs):
    
    # Verificar si el usuario ya existe en el diccionario
    if usuario in suscripciones:
        if suscripcion not in suscripciones[usuario]:
            suscripciones[usuario].append(suscripcion)
    else:
        # Agregar con una nueva lista
        suscripciones[usuario] = [suscripcion]

    # Mostrar opciones adicionales 
    if kwargs:
        print(f"Opciones adicionales para {usuario}:")
        for clave, valor in kwargs.items():
            print(f"  {clave}: {valor}")

    return suscripciones


resultado_final = actualizar_suscripcion(usuario="Luis", suscripcion="mensual", auto_renovacion=True)
print(resultado_final)
