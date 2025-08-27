def organizar_eventos(*args):

    # Recorrer los eventos con enumerate para numerarlos desde 1
    for i, evento in enumerate(args, numero=1):
        print(f"{i}. {evento}")


# Llamar a la función organizar_eventos
organizar_eventos("Concierto", "Exposición de arte", "Conferencia")
