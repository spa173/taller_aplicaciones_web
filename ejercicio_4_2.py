def generar_reporte(titulo, *secciones, **firmas):
    print(f"=== {titulo} ===")
    for idx, sec in enumerate(secciones, 1):
        print(f" {idx}. {sec}")
    for rol, nombre in firmas.items():
        print(f"Firmado por [{rol}]: {nombre}")

secciones_base = ("Resumen Ejecutivo", "Metodologia")
secciones_extra = ["Resultados", "Conclusiones"]

generar_reporte(
    "Reporte Trimestral",
    *secciones_base,
    *secciones_extra,
    auditor="Carlos M.",
    director="Ana P."
)
