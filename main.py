# Sistema integrado - Tarea 5
# Oscar Alberto Buendia Cleves

# -------------------------
# Módulo de la Tarea 3
# -------------------------

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def consultar_registro(direccion):
    return mppt_phocos.get(direccion)


# -------------------------
# Módulo de la Tarea 2
# -------------------------

def controlar_caudal(caudal):
    if caudal > 25:
        return "VALIDACIÓN: Lote descartado por turbulencia"

    if caudal < 12:
        return "Abrir electroválvula"

    if 12 <= caudal <= 18:
        return "Caudal en zona óptima"

    return "Cerrar compuerta por exceso de flujo"


# -------------------------
# Sistema principal
# -------------------------

def main():
    print("=== Sistema Integrado ===")

    caudal = 15
    resultado = controlar_caudal(caudal)
    print(resultado)

    registro = consultar_registro("0x10")
    print(registro)


if __name__ == "__main__":
    main()
