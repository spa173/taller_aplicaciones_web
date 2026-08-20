def conectar_api(endpoint, timeout=30, retries=3, use_ssl=True):
    protocolo = "https" if use_ssl else "http"
    return f"CONNECT {protocolo}://{endpoint} [Timeout: {timeout}s | Reintentos: {retries}]"

print(conectar_api("api.midominio.com/v1"))
print(conectar_api("insecure.local", timeout=10, retries=1, use_ssl=False))
