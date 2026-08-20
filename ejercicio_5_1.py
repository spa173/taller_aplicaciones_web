def procesar_coleccion(lista_datos, funcion_transformacion, funcion_filtro):
    return [funcion_transformacion(x) for x in lista_datos if funcion_filtro(x)]

datos = [1, 2, 3, 4, 5, 6, 7, 8]
resultado = procesar_coleccion(
    lista_datos=datos,
    funcion_transformacion=lambda x: x * 2,
    funcion_filtro=lambda x: x % 2 == 0
)
print(resultado)
