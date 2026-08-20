def calcular_metricas(*numeros, **opciones):
    if not numeros:
        return 0.0

    operacion = opciones.get("operacion", "suma")
    redondear = opciones.get("redondear", False)

    if operacion == "suma":
        resultado = sum(numeros)
    elif operacion == "promedio":
        resultado = sum(numeros) / len(numeros)
    else:
        raise ValueError(f"Operacion no soportada: {operacion}")

    if redondear is True:
        return round(resultado, 2)
    elif isinstance(redondear, int):
        return round(resultado, redondear)
    
    return resultado

print(calcular_metricas(10, 20, 35, 45, operacion="promedio", redondear=1))
print(calcular_metricas(5.234, 1.456, operacion="suma", redondear=2))
