"""Pruebas básicas. Ejecutar desde la carpeta del proyecto: python -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import estadisticas
import logica


class TestLogica(unittest.TestCase):
    def test_todos_los_casos(self):
        casos = {
            ("piedra", "tijera"): "jugador", ("piedra", "papel"): "computadora",
            ("papel", "piedra"): "jugador", ("papel", "tijera"): "computadora",
            ("tijera", "papel"): "jugador", ("tijera", "piedra"): "computadora",
        }
        for (j, c), esperado in casos.items():
            self.assertEqual(logica.determinar_ganador(j, c), esperado)
        for o in logica.OPCIONES:
            self.assertEqual(logica.determinar_ganador(o, o), "empate")

    def test_normalizar(self):
        self.assertEqual(logica.normalizar_jugada(" PIEDRA "), "piedra")
        self.assertEqual(logica.normalizar_jugada("t"), "tijera")
        self.assertIsNone(logica.normalizar_jugada("lagarto"))

    def test_ganador_partida(self):
        self.assertEqual(logica.hay_ganador_partida(3, 1, 3), "jugador")
        self.assertIsNone(logica.hay_ganador_partida(2, 2, 3))


class TestEstadisticas(unittest.TestCase):
    def test_resumen(self):
        h = [
            {"jugador": "piedra", "computadora": "tijera", "resultado": "jugador"},
            {"jugador": "piedra", "computadora": "papel", "resultado": "computadora"},
            {"jugador": "papel", "computadora": "papel", "resultado": "empate"},
        ]
        r = estadisticas.resumen(h)
        self.assertEqual((r["victorias"], r["derrotas"], r["empates"]), (1, 1, 1))
        self.assertEqual(r["favorita"], "piedra")
        self.assertEqual(len(h), 3)  # no se modifica


if __name__ == "__main__":
    unittest.main()
