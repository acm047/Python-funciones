def solo_impares(numeros):
    impares = []
    for n in numeros:
        if n % 2 != 0:
            impares.append(n)
    return impares

print("Impares:", solo_impares([1, 2, 3, 4, 5, 6]))