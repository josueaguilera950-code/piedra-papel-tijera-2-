"""Piedra, Papel o Tijera Digital - punto de entrada del programa."""

import random

import estadisticas
import interfaz
import logica


def jugar_partida(nombre):
    """Juega una partida completa.

    Devuelve (historial_de_rondas, resumen_de_la_partida).
    """
    victorias_necesarias = interfaz.pedir_victorias_necesarias()
    puntos_jugador = 0
    puntos_computadora = 0
    historial = []
    numero_ronda = 0

    # Bucle de rondas: continúa hasta que alguien alcance las victorias necesarias
    while logica.hay_ganador_partida(
        puntos_jugador, puntos_computadora, victorias_necesarias
    ) is None:
        numero_ronda += 1
        jugador = interfaz.pedir_jugada(nombre)
        computadora = logica.jugada_aleatoria(random.choice)
        resultado = logica.determinar_ganador(jugador, computadora)

        if resultado == "jugador":
            puntos_jugador += 1
        elif resultado == "computadora":
            puntos_computadora += 1

        historial.append(
            {"jugador": jugador, "computadora": computadora, "resultado": resultado}
        )
        interfaz.mostrar_ronda(numero_ronda, nombre, jugador, computadora, resultado)
        interfaz.mostrar_marcador(nombre, puntos_jugador, puntos_computadora)

    ganador = logica.hay_ganador_partida(
        puntos_jugador, puntos_computadora, victorias_necesarias
    )
    interfaz.mostrar_ganador_partida(nombre, ganador)
    resumen_partida = {
        "ganador": ganador,
        "meta": victorias_necesarias,
        "marcador": f"{puntos_jugador}-{puntos_computadora}",
    }
    return historial, resumen_partida


def main():
    interfaz.mostrar_bienvenida()
    nombre = interfaz.pedir_nombre()

    historial_total = []   # todas las rondas jugadas en la sesión
    partidas = []          # resumen de cada partida

    # Bucle del menú principal
    salir = False
    while not salir:
        opcion = interfaz.mostrar_menu(nombre)

        if opcion == "1":
            rondas, resumen_partida = jugar_partida(nombre)
            historial_total = historial_total + rondas
            resumen_partida["numero"] = len(partidas) + 1
            partidas = partidas + [resumen_partida]
            interfaz.mostrar_estadisticas(estadisticas.resumen(historial_total))
            interfaz.esperar_enter()
        elif opcion == "2":
            interfaz.mostrar_reglas()
            interfaz.esperar_enter()
        elif opcion == "3":
            interfaz.mostrar_historial_partidas(
                partidas,
                estadisticas.partidas_ganadas(partidas, "jugador"),
                estadisticas.partidas_ganadas(partidas, "computadora"),
            )
            if historial_total:
                interfaz.mostrar_estadisticas(estadisticas.resumen(historial_total))
            interfaz.esperar_enter()
        else:
            salir = True

    print(f"\n¡Gracias por jugar, {nombre}!")


if __name__ == "__main__":
    main()
