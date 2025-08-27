def configurar_app(**kwargs):
    
    configuraciones = {}

    for clave, valor in kwargs.items():
        configuraciones[clave] = valor

    return configuraciones
config = configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)

print("Configuraciones aplicadas:")
print(config)