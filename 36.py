# Inventario inicial
inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
}


def actualizar_inventario(tienda, **productos):
    if tienda not in inventario:
        
        # Si la tienda no existe se crea con los productos dados
        inventario[tienda] = {} 

    for producto, cantidad in productos.items():
        
        # Si el producto ya existe, se actualiza la cantidad caso contrario se agrega con la cantidad dada
        if producto in inventario[tienda]:
            inventario[tienda][producto] += cantidad
        else:
            inventario[tienda][producto] = cantidad

    return inventario


# Llamar a la función
resultado = actualizar_inventario(tienda="Tienda A", producto_1=10, producto_2=-5)

print(resultado)
