class EventDispatcher:
    def __init__(self, detener_en_error=False):
        self.listeners = {}
        self.detener_en_error = detener_en_error

    def registrar(self, evento, callback, *args_fijos, **kwargs_fijos):
        if evento not in self.listeners:
            self.listeners[evento] = []
        self.listeners[evento].append({
            "callback": callback,
            "args": args_fijos,
            "kwargs": kwargs_fijos
        })

    def _sanitizar_payload(self, datos):
        if isinstance(datos, dict):
            return {k: self._sanitizar_payload(v) for k, v in datos.items()}
        elif isinstance(datos, list):
            return [self._sanitizar_payload(elem) for elem in datos]
        elif isinstance(datos, str):
            return datos.strip()
        return datos

    def emitir(self, evento, payload=None):
        if evento not in self.listeners:
            return

        payload_limpio = self._sanitizar_payload(payload or {})

        for suscripcion in self.listeners[evento]:
            fn = suscripcion["callback"]
            args = suscripcion["args"]
            kwargs = {**suscripcion["kwargs"], **payload_limpio}
            
            try:
                fn(*args, **kwargs)
            except Exception as err:
                print(f"[Dispatcher Error] en handler '{fn.__name__}': {err}")
                if self.detener_en_error:
                    raise err

dispatcher = EventDispatcher(detener_en_error=False)

def enviar_correo_bienvenida(prefijo, nombre, email, **contexto):
    print(f"[{prefijo}] Correo enviado a {nombre} ({email})")

def registrar_auditoria(usuario, **contexto):
    print(f"[AUDITORIA] Registro creado para: {usuario}")

dispatcher.registrar("usuario_creado", enviar_correo_bienvenida, "MAIL-SERVICE")
dispatcher.registrar("usuario_creado", registrar_auditoria)

nuevo_usuario_payload = {
    "nombre": "  Brayan Maldonado  ",
    "email": " brayan@example.com ",
    "usuario": "bmaldonado"
}

dispatcher.emitir("usuario_creado", nuevo_usuario_payload)
