# Diccionario anidado corregido
mppt_phocos = {
    "0x10": {"hardware_source": "PV_ARRAY", "max_safe_value": 150.0, "system_flag": True},
    "0x11": {"hardware_source": "BATTERY", "max_safe_value": 60.0, "system_flag": True},
    "0x15": {"hardware_source": "LOAD_RELAY", "max_safe_value": 20.0, "system_flag": False},
}

# Índice auxiliar para poder buscar también por nombre de registro (hardware_source)
indice_por_nombre = {
    reg["hardware_source"].upper(): direccion
    for direccion, reg in mppt_phocos.items()
}

MAX_INTENTOS = 5  # Control numérico para evitar desbordamiento del ciclo

def buscar_registro(clave: str):
    
    clave_normalizada = clave.strip().upper()

    # Intento 1: buscar directamente como dirección hexadecimal
    direccion = clave.strip().lower()
    registro = mppt_phocos.get(direccion)

    if registro is not None:
        return direccion, registro

    # Intento 2: buscar como nombre de hardware_source
    direccion_desde_nombre = indice_por_nombre.get(clave_normalizada)
    if direccion_desde_nombre is not None:
        return direccion_desde_nombre, mppt_phocos.get(direccion_desde_nombre)

    return None, None

def mostrar_registro(direccion: str, registro: dict):
    print("\n--- Especificaciones del registro ---")
    print(f"Dirección        : {direccion}")
    print(f"Origen (hardware) : {registro.get('hardware_source', 'N/D')}")
    print(f"Valor máximo seguro: {registro.get('max_safe_value', 'N/D')}")
    print(f"Bandera de sistema : {registro.get('system_flag', 'N/D')}")
    print("--------------------------------------\n")

def main():
    print("=== Consulta de Registros MPPT Phocos ===")
    print("Direcciones disponibles:", ", ".join(mppt_phocos.keys()))
    print("Nombres disponibles   :", ", ".join(indice_por_nombre.keys()))
    print(f"(Máximo {MAX_INTENTOS} intentos por sesión)\n")

    intentos = 0

    while intentos < MAX_INTENTOS:
        intentos += 1
        entrada = input(
            f"[Intento {intentos}/{MAX_INTENTOS}] "
            "Ingrese dirección hex (ej: 0x10) o nombre (ej: PV_ARRAY), "
            "o 'salir' para terminar: "
        )

        if entrada.strip().lower() == "salir":
            print("Sesión finalizada por el usuario.")
            break

        direccion, registro = buscar_registro(entrada)

        if registro is not None:
            mostrar_registro(direccion, registro)
        else:
            print(f"No se encontró ningún registro para '{entrada}'. Intente de nuevo.\n")

        if intentos == MAX_INTENTOS:
            print("Se alcanzó el número máximo de intentos. Finalizando para evitar desbordamiento.")

if __name__ == "__main__":
    main()
