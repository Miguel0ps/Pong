# Pong clásico con Pygame

Réplica sencilla del clásico **Pong**, desarrollada en Python con **Pygame** como proyecto académico. Dos jugadores comparten el teclado y compiten por anotar la mayor cantidad de puntos.

![Pantalla de juego de Pong](capturas/juego.png)

## Características

- Menú principal con las opciones **Jugar**, **Instrucciones** y **Salir**.
- Partida local para dos jugadores.
- Movimiento vertical de ambas paletas.
- Rebotes de la pelota en los bordes superior e inferior.
- Rebotes en las paletas y detección de puntos.
- Marcador visible para ambos jugadores.
- Reinicio automático de la pelota después de cada punto.
- Efectos de sonido para colisiones y puntos.
- Pantalla de instrucciones integrada.
- Ciclo de juego controlado a 60 FPS con `pygame.time.Clock()`.

## Capturas

| Menú principal | Instrucciones |
|:---:|:---:|
| ![Menú principal](capturas/menu.png) | ![Pantalla de instrucciones](capturas/instrucciones.png) |

## Controles

| Acción | Jugador 1 (izquierda) | Jugador 2 (derecha) |
|:---|:---:|:---:|
| Subir la paleta | `W` | `↑` |
| Bajar la paleta | `S` | `↓` |
| Volver al menú durante la partida | `ESC` | `ESC` |

En el menú se puede navegar con `W`/`S` o con las flechas, confirmar con `Enter` o hacer clic con el mouse. En la pantalla de instrucciones se vuelve con `ESC`, `Enter` o un clic.

## Requisitos

- Python 3.8 o superior (probado con Python 3.12.10).
- Pygame 2.6.1 (o una versión compatible).

## Instalación y ejecución

1. Descarga o clona este repositorio y entra en la carpeta del proyecto.

2. Instala Pygame:

   ```bash
   python -m pip install pygame
   ```

3. Ejecuta el juego:

   ```bash
   python pong.py
   ```

En Windows también se puede usar `py` en lugar de `python`:

```powershell
py -m pip install pygame
py pong.py
```

> Los archivos `beep.mp3` y `ping.wav` deben permanecer en la misma carpeta que `pong.py`.

## Estructura del proyecto

```text
Pong/
├── pong.py
├── beep.mp3
├── ping.wav
├── README.md
└── capturas/
    ├── menu.png
    ├── juego.png
    └── instrucciones.png
```

## Organización del código

El juego está contenido en un único archivo para mantenerlo sencillo y fácil de explicar.

| Función | Responsabilidad |
|:---|:---|
| `mostrar_menu()` | Dibuja el menú y gestiona la navegación con teclado y mouse. |
| `mostrar_instrucciones()` | Muestra los controles y las reglas básicas del juego. |
| `mover_paletas()` | Mueve ambas paletas y evita que salgan de la pantalla. |
| `mover_pelota()` | Actualiza la posición de la pelota. |
| `detectar_colisiones()` | Gestiona los rebotes en paredes y paletas. |
| `actualizar_marcador()` | Suma puntos y reinicia la pelota después de cada anotación. |
| `reiniciar_pelota()` | Coloca la pelota en el centro y define su nueva dirección. |
| `dibujar_juego()` | Dibuja paletas, pelota, línea central, marcador y ayuda. |
| `jugar_partida()` | Contiene el ciclo principal de una partida. |
| `main()` | Inicializa Pygame, carga los sonidos y controla las pantallas. |

## Sonidos

- `beep.mp3`: se reproduce cuando cualquiera de los dos jugadores anota un punto.
- `ping.wav`: se reproduce cuando la pelota rebota en un borde o en una paleta.

## Contexto académico

Proyecto desarrollado como práctica de **Computación Gráfica**, priorizando un código claro, legible y sin dependencias innecesarias.
