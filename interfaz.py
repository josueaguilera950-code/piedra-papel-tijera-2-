"""Módulo de interfaz: toda la entrada/salida por consola."""

from logica import normalizar_jugada


def mostrar_bienvenida():
    print("=" * 40)
    print("   PIEDRA, PAPEL O TIJERA DIGITAL")
    print("=" * 40)


def pedir_nombre():
    """Pide el nombre del jugador (si lo deja vacío usa 'Jugador')."""
    nombre = input("¿Cómo te llamas? ").strip()
    return nombre if nombre else "Jugador"


def mostrar_menu(nombre):
    """Muestra el menú principal y devuelve la opción válida elegida."""
    while True:
        print(f"\n--- MENÚ PRINCIPAL ({nombre}) ---")
        print("1. Jugar una partida")
        print("2. Ver reglas")
        print("3. Ver historial y estadísticas")
        print("4. Salir")
        opcion = input("Elige una opción (1-4): ").strip()
        if opcion in ("1", "2", "3", "4"):
            return opcion
        print("Opción no válida. Escribe un número del 1 al 4.")


def mostrar_reglas():
    print("\n--- REGLAS ---")
    print("Piedra vence a tijera.")
    print("Tijera vence a papel.")
    print("Papel vence a piedra.")
    print("Si ambos eligen lo mismo, es empate y la ronda no suma puntos.")
    print("Gana la partida quien llegue primero a las victorias elegidas.")
    print("Puedes escribir la palabra completa o solo p, a, t.")


def pedir_victorias_necesarias():
    """Pregunta a cuántas victorias se juega. Repite hasta recibir 3, 5 o 7."""
    while True:
        valor = input("¿A cuántas victorias quieres jugar? (3, 5 o 7): ").strip()
        if valor in ("3", "5", "7"):
            return int(valor)
        print("Opción no válida. Escribe 3, 5 o 7.")


def pedir_jugada(nombre):
    """Pide la jugada y repite hasta que sea válida."""
    while True:
        texto = input(f"{nombre}, elige piedra (p), papel (a) o tijera (t): ")
        jugada = normalizar_jugada(texto)
        if jugada is not None:
            return jugada
        print("Jugada no válida. Intenta de nuevo.")


def mostrar_ronda(numero, nombre, jugador, computadora, resultado):
    print(f"\nRonda {numero}: {nombre} -> {jugador} | computadora -> {computadora}")
    if resultado == "empate":
        print("Resultado: ¡Empate!")
    elif resultado == "jugador":
        print("Resultado: ¡Ganaste la ronda!")
    else:
        print("Resultado: La computadora gana la ronda.")


def mostrar_marcador(nombre, puntos_jugador, puntos_computadora):
    print(f"Marcador -> {nombre}: {puntos_jugador} | Computadora: {puntos_computadora}")


def mostrar_ganador_partida(nombre, ganador):
    print("\n" + "*" * 40)
    if ganador == "jugador":
        print(f"¡FELICIDADES {nombre.upper()}! Ganaste la partida.")
    else:
        print("La computadora ganó la partida. ¡Suerte la próxima!")
    print("*" * 40)


def mostrar_estadisticas(stats):
    print("\n--- Estadísticas ---")
    print(f"Rondas jugadas        : {stats['rondas']}")
    print(f"Victorias             : {stats['victorias']}")
    print(f"Derrotas              : {stats['derrotas']}")
    print(f"Empates               : {stats['empates']}")
    print(f"% de victorias        : {stats['porcentaje']:.1f}%")
    print(f"Jugada favorita       : {stats['favorita']}")
    print(f"Mayor racha de victorias: {stats['racha']}")


def mostrar_historial_partidas(partidas, ganadas_jugador, ganadas_computadora):
    print("\n--- Historial de partidas ---")
    if not partidas:
        print("Aún no has jugado ninguna partida.")
        return
    for p in partidas:
        quien = "Ganaste" if p["ganador"] == "jugador" else "Perdiste"
        print(f"Partida {p['numero']} (a {p['meta']}): {quien} {p['marcador']}")
    print(f"Partidas ganadas: {ganadas_jugador} | perdidas: {ganadas_computadora}")


def esperar_enter():
    input("\nPresiona Enter para continuar...")
