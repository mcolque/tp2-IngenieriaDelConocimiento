def publicar(usuario, texto, **kwargs):
    
    publicacion = {
        "usuario": usuario,
        "texto": texto,
        "etiquetas": kwargs.get("etiquetas", []),
        "visibilidad": kwargs.get("visibilidad", "publica"),
        "likes": kwargs.get("likes", 0),
    }
    
    return publicacion


administrar_publicacion = publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"], visibilidad="publica", likes=100)

print(administrar_publicacion)