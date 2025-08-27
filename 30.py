def configurar_perfiles(lista_usuarios, **kwargs):
    
    perfiles = {}
    
    # Obtener solo los valores de configuración como lista
    configuraciones = list(kwargs.values())
    
    # Asignar esas configuraciones a cada usuario
    for usuario in lista_usuarios:
        perfiles[usuario] = configuraciones
    
    return perfiles


usuarios = ["Ana", "Luis", "María"]

perfiles_usuarios = configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False)

print(perfiles_usuarios)
