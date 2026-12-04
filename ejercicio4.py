def producto_lista(numeros):
    producto = 1
    for n in numeros:
        producto *= n
    return producto

print("Producto:", producto_lista([2, 3, 4]))