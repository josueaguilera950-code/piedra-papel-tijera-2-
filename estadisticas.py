"""Estadísticas con programación funcional (map, filter, sum).

El historial es una lista de diccionarios:
{"jugador": "piedra", "computadora": "papel", "resultado": "computadora"}
"""


def contar_resultado(historial, resultado):
    """Cuenta cuántas rondas tuvieron un resultado dado, usando filter."""
    return len(list(filter(lambda r: r["resultado"] == resultado, historial)))


def porcentaje_victorias(historial):
    """Porcentaje de rondas ganadas por el jugador."""
    if not historial:
        return 0.0
    return contar_resultado(historial, "jugador") * 100 / len(historial)


def jugadas_del_jugador(historial):
    """Lista de jugadas del jugador, usando map."""
    return list(map(lambda r: r["jugador"], historial))


def jugada_favorita(historial):
    """Jugada que más repite el jugador (None si no hay historial)."""
    jugadas = jugadas_del_jugador(historial)
    if not jugadas:
        return None
    return max(set(jugadas), key=jugadas.count)


def resumen(historial):
    """Diccionario con todas las estadísticas (no modifica el historial)."""
    return {
        "rondas": len(historial),
        "victorias": contar_resultado(historial, "jugador"),
        "derrotas": contar_resultado(historial, "computadora"),
        "empates": contar_resultado(historial, "empate"),
        "porcentaje": porcentaje_victorias(historial),
        "favorita": jugada_favorita(historial),
        "racha": racha_maxima(historial),
    }


def racha_maxima(historial):
    """Mayor cantidad de victorias seguidas del jugador."""
    racha = 0
    mejor = 0
    for ronda in historial:
        if ronda["resultado"] == "jugador":
            racha += 1
            mejor = max(mejor, racha)
        else:
            racha = 0
    return mejor


def partidas_ganadas(partidas, quien):
    """Cuenta las partidas ganadas por 'jugador' o 'computadora' (usa filter)."""
    return len(list(filter(lambda p: p["ganador"] == quien, partidas)))
