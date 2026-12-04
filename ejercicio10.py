def nombres_por_letra(nombres, letra):
    resultado = []
    for nombre in nombres:
        if nombre.lower().startswith(letra.lower()):
            resultado.append(nombre)
    return resultado

print("Coincidencias:", nombres_por_letra(["Ana", "Andres", "Beatriz", "Carlos"], "a"))