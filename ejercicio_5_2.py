def ejecutar_mision(nombre_tarea, al_exito=None, al_error=None):
    try:
        if "fallar" in nombre_tarea.lower():
            raise RuntimeError("Fallo critico en la tarea.")
        
        resultado_computo = f"Datos procesados exitosamente de '{nombre_tarea}'"
        if callable(al_exito):
            al_exito(nombre_tarea, resultado_computo)
            
    except Exception as err:
        if callable(al_error):
            al_error(nombre_tarea, str(err))

def hook_exito(tarea, res):
    print(f"[SUCCESS] {tarea} -> {res}")

def hook_error(tarea, err):
    print(f"[FAIL] {tarea} -> {err}")

ejecutar_mision("Sincronizar_DB", al_exito=hook_exito, al_error=hook_error)
ejecutar_mision("Fallar_Migracion", al_exito=hook_exito, al_error=hook_error)
