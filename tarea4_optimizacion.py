import warnings

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 279.9] * 4000

ANGULO_MIN_SERVO = 0.0
ANGULO_MAX_SERVO = 180.0


def procesar_coordenadas_servo(angulos):
    """Convierte cada ángulo decimal a entero (trunca hacia cero).

    Emite una alerta si hay lecturas fuera del rango físico del servo
    (0° a 180°).
    """
    if min(angulos) < ANGULO_MIN_SERVO or max(angulos) > ANGULO_MAX_SERVO:
        warnings.warn("ALERTA: lectura fuera del rango físico del servo "
                      "(0° a 180°).", stacklevel=2)
    return [int(angulo) for angulo in angulos]
