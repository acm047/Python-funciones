def elementos_comunes(lista1, lista2):
    comunes = []
    for elem in lista1:
        if elem in lista2 and elem not in comunes:
            comunes.append(elem)
    return comunes

print("Comunes:", elementos_comunes([1, 2, 1], [2, 3, 2, 4]))