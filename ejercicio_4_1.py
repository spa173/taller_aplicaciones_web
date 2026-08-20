def inicializar_db(host, puerto, db_name, usuario, password):
    return f"Conectado a {usuario}@{host}:{puerto}/{db_name}"

config = {
    "host": "cluster-db.internal",
    "puerto": 5432,
    "db_name": "production_v2",
    "usuario": "app_user",
    "password": "S3cur3P@ss!"
}

conexion = inicializar_db(**config)
print(conexion)
