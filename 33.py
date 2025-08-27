def hacer_reserva(reservas, fecha, nombre, habitacion, precio):
    
    # Si la fecha no existe, creamos la lista de reservas para esa fecha
    if fecha not in reservas:
        reservas[fecha] = []

    # Verificar si la habitación ya está reservada ese día
    for reserva in reservas[fecha]:
        if reserva[1] == habitacion: # índice 1 = número de habitación
            return False # Habitación ocupada ese día

    # Si la habitación está disponible agregamos la reserva
    reservas[fecha].append((nombre, habitacion, precio))
    return True # Reserva exitosa


# Diccionario de reservas existente
reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}


# Intentar hacer una nueva reserva
resultado = hacer_reserva(reservas, "2024-08-15", "María", 103, 160)
print("¿Reserva exitosa?", resultado)

# Intentar reservar una habitación ya ocupada
resultado2 = hacer_reserva(reservas, "2024-08-15", "Pedro", 101, 150)
print("¿Reserva exitosa?", resultado2)

print(reservas)
