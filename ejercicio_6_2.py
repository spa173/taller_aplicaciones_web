def aplanar_lista(lista_anidada):
    plana = []
    for elemento in lista_anidada:
        if isinstance(elemento, list):
            plana.extend(aplanar_lista(elemento))
        else:
            plana.append(elemento)
    return plana

datos_anidados = [1, [2, [3, 4], 5], 6, [7]]
print(aplanar_lista(datos_anidados))
