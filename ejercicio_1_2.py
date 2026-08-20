def aplicar_impuesto(tasa_iva, lista_precios):
    for i in range(len(lista_precios)):
        lista_precios[i] = round(lista_precios[i] * (1 + tasa_iva), 2)
    tasa_iva = 0.0

iva = 0.19
precios = [100.0, 250.0, 50.0]

print("Antes:", iva, precios)
aplicar_impuesto(iva, precios)
print("Despues:", iva, precios)
