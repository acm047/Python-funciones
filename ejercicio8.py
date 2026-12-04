def cadena_mas_larga(cadenas):
    mas_larga = cadenas[0]
    for texto in cadenas:
        if len(texto) > len(mas_larga):
            mas_larga = texto
    return mas_larga

nombres = ["Pepe", "Juan", "María", "Ana"]
print("Más larga:", cadena_mas_larga(nombres))