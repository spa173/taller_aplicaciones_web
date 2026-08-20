def auditar_evento(nivel, *etiquetas, **metadatos):
    partes = [f"[{nivel.upper()}]"]
    
    if etiquetas:
        tags_formateados = ", ".join(f"#{t.lstrip('#')}" for t in etiquetas)
        partes.append(f"Tags: {tags_formateados}")
    
    if metadatos:
        meta_formateados = ", ".join(f"{k}: {v}" for k, v in metadatos.items())
        partes.append(f"Metadatos -> {meta_formateados}")
    
    if len(partes) == 1:
        print(partes[0])
    else:
        print(f"{partes[0]} {' | '.join(partes[1:])}")

auditar_evento("ERROR", "seguridad", "auth", usuario="admin", ip="192.168.1.50", intento=3)
auditar_evento("INFO")
