# Diagramas del sistema

GitHub dibuja estos diagramas automáticamente.

## 1. Diagrama de casos de uso

```mermaid
flowchart LR
    J((Jugador))
    C((Computadora))
    subgraph Sistema["Sistema Piedra, Papel o Tijera"]
        U1[Elegir victorias necesarias]
        U2[Elegir jugada]
        U3[Validar jugada]
        U4[Generar jugada aleatoria]
        U5[Determinar ganador de ronda]
        U6[Ver marcador]
        U7[Ver estadísticas]
        U8[Jugar otra partida]
    end
    J --> U1
    J --> U2
    J --> U6
    J --> U7
    J --> U8
    U2 -.incluye.-> U3
    C --> U4
    U2 -.incluye.-> U5
    U4 -.incluye.-> U5
```

## 2. Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar bienvenida]
    B --> C[Pedir victorias necesarias: 3, 5 o 7]
    C --> D{¿Alguien alcanzó las victorias?}
    D -- No --> E[Pedir jugada al usuario]
    E --> F{¿Jugada válida?}
    F -- No --> E
    F -- Sí --> G[Computadora elige al azar]
    G --> H[Determinar ganador de la ronda]
    H --> I[Actualizar marcador e historial]
    I --> D
    D -- Sí --> J[Mostrar ganador de la partida]
    J --> K[Mostrar estadísticas]
    K --> L{¿Jugar otra vez?}
    L -- Sí --> C
    L -- No --> M([Fin])
```

## 3. Diagrama de arquitectura

```mermaid
flowchart TB
    subgraph Usuario
        U[Jugador en consola]
    end
    subgraph Presentacion["Capa de presentación"]
        I[interfaz.py<br/>entrada y salida]
    end
    subgraph Control["Capa de control"]
        M[main.py<br/>bucle principal y coordinación]
    end
    subgraph Negocio["Capa de lógica"]
        L[logica.py<br/>reglas y funciones puras]
        E[estadisticas.py<br/>map, filter, sum]
    end
    subgraph Externo["Recursos externos"]
        R[módulo random]
        G[GitHub<br/>control de versiones]
    end
    U <--> I
    I <--> M
    M --> L
    M --> E
    L --> R
    M -.código versionado.-> G
```
