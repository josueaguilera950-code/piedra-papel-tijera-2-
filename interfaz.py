"""Módulo de interfaz: toda la entrada/salida por consola."""

from logica import normalizar_jugada


def mostrar_bienvenida():
    print("=" * 40)
    print("   PIEDRA, PAPEL O TIJERA DIGITAL")
    print("=" * 40)


def pedir_victorias_necesarias():
    """Pregunta a cuántas victorias se juega. Repite hasta recibir 3, 5 o 7."""
    while True:
        valor = input("¿A cuántas victorias quieres jugar? (3, 5 o 7): ").strip()
        if valor in ("3", "5", "7"):
            return int(valor)
        print("Opción no válida. Escribe 3, 5 o 7.")


def pedir_jugada():
    """Pide la jugada y repite hasta que sea válida."""
    while True:
        texto = input("Elige piedra (p), papel (a) o tijera (t): ")
        jugada = normalizar_jugada(texto)
        if jugada is not None:
            return jugada
        print("Jugada no válida. Intenta de nuevo.")


def mostrar_ronda(numero, jugador, computadora, resultado):
    print(f"\nRonda {numero}: tú -> {jugador} | computadora -> {computadora}")
    if resultado == "empate":
        print("Resultado: ¡Empate!")
    elif resultado == "jugador":
        print("Resultado: ¡Ganaste la ronda!")
    else:
        print("Resultado: La computadora gana la ronda.")


def mostrar_marcador(puntos_jugador, puntos_computadora):
    print(f"Marcador -> Tú: {puntos_jugador} | Computadora: {puntos_computadora}")


def mostrar_ganador_partida(ganador):
    print("\n" + "*" * 40)
    if ganador == "jugador":
        print("¡FELICIDADES! Ganaste la partida.")
    else:
        print("La computadora ganó la partida. ¡Suerte la próxima!")
    print("*" * 40)


def mostrar_estadisticas(stats):
    print("\n--- Estadísticas de la partida ---")
    print(f"Rondas jugadas : {stats['rondas']}")
    print(f"Victorias      : {stats['victorias']}")
    print(f"Derrotas       : {stats['derrotas']}")
    print(f"Empates        : {stats['empates']}")
    print(f"% de victorias : {stats['porcentaje']:.1f}%")
    print(f"Jugada favorita: {stats['favorita']}")


def preguntar_jugar_otra_vez():
    while True:
        r = input("\n¿Quieres jugar otra partida? (s/n): ").strip().lower()
        if r in ("s", "si", "sí"):
            return True
        elif r in ("n", "no"):
            return False
        print("Responde s o n.")
