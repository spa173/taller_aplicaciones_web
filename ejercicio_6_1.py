def buscar_clave_profunda(estructura, clave_objetivo):
    if not isinstance(estructura, dict):
        return None
        
    if clave_objetivo in estructura:
        return estructura[clave_objetivo]
    
    for valor in estructura.values():
        if isinstance(valor, dict):
            resultado = buscar_clave_profunda(valor, clave_objetivo)
            if resultado is not None:
                return resultado
    return None

payload = {
    "app": {
        "servicios": {
            "auth": {"puerto": 8080},
            "database": {"credenciales": {"api_secret": "TOKEN_SECRETO_99"}}
        }
    }
}
print(buscar_clave_profunda(payload, "api_secret"))
