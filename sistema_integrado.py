"""Sistema integrado de control de presion y registros MPU6050."""


REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100,
    },
}

UMBRAL_CRITICO_BAR = 6.0
UMBRAL_BAJO_BAR = 2.0
UMBRAL_NOMINAL_BAR = 4.5


def controlar_presion_gas(presion_inicial=1.0, total_lecturas=10):
    """Ejecuta el ciclo de dosificacion y supervision de presion."""
    presion_actual = float(presion_inicial)
    historial = []

    for _ in range(total_lecturas):
        if presion_actual >= UMBRAL_CRITICO_BAR:
            estado = "CRITICO: Ruptura inminente. Abortar."
            historial.append((round(presion_actual, 2), estado))
            break
        if presion_actual < UMBRAL_BAJO_BAR:
            estado = "Accion: Inyectando presion a la red"
            presion_actual += 0.5
        elif presion_actual <= UMBRAL_NOMINAL_BAR:
            estado = "Accion: Flujo nominal estabilizado"
            presion_actual += 0.1
        else:
            estado = "Accion: Purga de emergencia abierta"
            presion_actual -= 0.8

        historial.append((round(presion_actual, 2), estado))

    return presion_actual, historial


def obtener_configuracion_sensor(direccion_hex, registros=REGISTRO_MPU):
    """Consulta la configuracion de un registro del sensor MPU6050."""
    return registros.get(direccion_hex)


def ejecutar_sistema_integrado():
    """Punto de entrada principal para pruebas y medicion de CPU."""
    presion_final, bitacora = controlar_presion_gas()
    config_acel_x = obtener_configuracion_sensor("0x3B")
    return {
        "presion_final": presion_final,
        "bitacora": bitacora,
        "config_acel_x": config_acel_x,
    }


if __name__ == "__main__":
    resultado = ejecutar_sistema_integrado()
    for paso_presion, mensaje in resultado["bitacora"]:
        print(f"Presion: {paso_presion:.2f} | {mensaje}")
    print("Registro 0x3B:", resultado["config_acel_x"])
