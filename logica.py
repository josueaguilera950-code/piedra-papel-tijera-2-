"""Módulo de lógica del juego (funciones puras, sin entrada/salida)."""

OPCIONES = ("piedra", "papel", "tijera")

# Qué jugada vence a cuál: la clave le gana al valor
REGLAS = {
    "piedra": "tijera",
    "papel": "piedra",
    "tijera": "papel",
}

ATAJOS = {"p": "piedra", "a": "papel", "t": "tijera"}


def normalizar_jugada(texto):
    """Devuelve la jugada válida ('piedra', 'papel', 'tijera') o None si es inválida."""
    texto = texto.strip().lower()
    texto = ATAJOS.get(texto, texto)
    return texto if texto in OPCIONES else None


def determinar_ganador(jugador, computadora):
    """Función pura: devuelve 'jugador', 'computadora' o 'empate'."""
    if jugador == computadora:
        return "empate"
    elif REGLAS[jugador] == computadora:
        return "jugador"
    else:
        return "computadora"


def jugada_aleatoria(generador):
    """Elige una jugada usando el generador recibido (random.choice u otro)."""
    return generador(OPCIONES)


def hay_ganador_partida(puntos_jugador, puntos_computadora, victorias_necesarias):
    """Devuelve 'jugador', 'computadora' o None si la partida sigue."""
    if puntos_jugador >= victorias_necesarias:
        return "jugador"
    elif puntos_computadora >= victorias_necesarias:
        return "computadora"
    return None
