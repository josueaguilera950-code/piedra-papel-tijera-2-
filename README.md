# Piedra, Papel o Tijera Digital

**Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

## Integrantes
- Christopher Josue Aguilera Mena

## Fecha
13/12/2026

## Objetivo del sistema
Desarrollar un juego funcional de Piedra, Papel o Tijera donde el usuario juega contra la computadora, con validación de datos, múltiples rondas, marcador y estadísticas, aplicando diseño, programación estructurada, programación funcional y control de versiones.

## Descripción de funcionalidades
1. **Partidas configurables:** se juega a 3, 5 o 7 victorias.
2. **Validación de entrada:** acepta `piedra`, `papel`, `tijera` o las letras `p`, `a`, `t`; si es inválida, vuelve a preguntar.
3. **Jugada aleatoria** de la computadora.
4. **Decisión del ganador** de cada ronda (condicionales).
5. **Marcador** actualizado en cada ronda (bucle de rondas).
6. **Estadísticas** (victorias, derrotas, empates, porcentaje y jugada favorita) calculadas con `map`, `filter` y `sum`.
7. **Jugar otra partida** sin cerrar el programa.

## Estructura del repositorio
```
piedra-papel-tijera/
├── main.py            # punto de entrada y bucle principal
├── logica.py          # reglas del juego (funciones puras)
├── estadisticas.py    # estadísticas con programación funcional
├── interfaz.py        # entrada/salida por consola
├── tests/test_juego.py
├── diagramas/         # casos_de_uso, flujo y arquitectura (Mermaid)
└── README.md
```

## Cómo ejecutarlo
Requiere Python 3.8 o superior.
```bash
git clone https://github.com/TU_USUARIO/piedra-papel-tijera.git
cd piedra-papel-tijera
python main.py
```
Pruebas: `python -m unittest discover tests`

## Diagramas
Los diagramas están en `diagramas/DIAGRAMAS.md`; GitHub los muestra dibujados automáticamente. También están en formato `.mermaid` por separado.

## Relación con la asignatura
| Unidad | Aplicación |
|---|---|
| 1 | Diagramas de casos de uso, flujo y arquitectura |
| 2 | Configuración de GitHub y entorno, commits por avance |
| 3 | `if/elif/else`, `while`, `for` y código comentado |
| 4 | Funciones puras, `map`, `filter`, `sum`, `lambda` |

## Impacto tecnológico
Digitalizar un juego tradicional amplía el acceso y registra datos del jugador, pero reduce la interacción presencial y plantea preguntas sobre el azar pseudoaleatorio y el uso de IA para predecir patrones de comportamiento.
