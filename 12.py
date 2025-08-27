def producto_mas_caro(lista_productos):

    producto_caro = lista_productos[0]

    for producto in lista_productos:
        if producto[1] > producto_caro[1]:
            producto_caro = producto
    
    return producto_caro

productos = [("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30)]

resultado = producto_mas_caro(productos)
print("Producto más caro:", resultado)