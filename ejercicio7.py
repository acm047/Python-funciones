def duplica(lista):
    for i in range(len(lista)):
        lista[i] = lista[i] * 2

numeros = [1, 2, 3]
duplica(numeros)
print("Lista duplicada:", numeros)