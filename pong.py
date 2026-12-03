"""
Pong clásico desarrollado con Python y Pygame.

Controles:
    Jugador 1 (izquierda): W (subir), S (bajar)
    Jugador 2 (derecha):   Flecha arriba / Flecha abajo
    ESC:                   volver al menú principal
"""

import os
import random

import pygame

# --- Configuración general ---
ANCHO = 900
ALTO = 600
FPS = 60

# --- Colores ---
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS = (150, 150, 150)

# --- Paletas ---
PALETA_ANCHO = 12
PALETA_ALTO = 90
PALETA_MARGEN = 30
PALETA_VELOCIDAD = 6

# --- Pelota ---
PELOTA_TAMANO = 14
PELOTA_VELOCIDAD_X = 5
PELOTA_VELOCIDAD_Y = 4

# --- Sonidos ---
SONIDO_PUNTO = "beep.mp3"
SONIDO_COLISION = "ping.wav"


def mostrar_menu(pantalla, reloj):
    """Muestra el menú y devuelve "jugar", "instrucciones" o "salir"."""
    fuente_titulo = pygame.font.Font(None, 100)
    fuente_opcion = pygame.font.Font(None, 56)
    fuente_pista = pygame.font.Font(None, 26)

    opciones = ["Jugar", "Instrucciones", "Salir"]
    acciones = ["jugar", "instrucciones", "salir"]
    seleccion = 0

    while True:
        reloj.tick(FPS)

        # Rectángulos de las opciones (se usan para dibujar y para el mouse).
        rects = []
        for i, opcion in enumerate(opciones):
            texto = fuente_opcion.render(opcion, True, BLANCO)
            rects.append(
                texto.get_rect(center=(ANCHO // 2, ALTO // 2 + 40 + i * 70))
            )

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"

            if evento.type == pygame.KEYDOWN:
                if evento.key in (pygame.K_UP, pygame.K_w):
                    seleccion = (seleccion - 1) % len(opciones)
                elif evento.key in (pygame.K_DOWN, pygame.K_s):
                    seleccion = (seleccion + 1) % len(opciones)
                elif evento.key in (
                    pygame.K_RETURN,
                    pygame.K_KP_ENTER,
                    pygame.K_SPACE,
                ):
                    return acciones[seleccion]

            if evento.type == pygame.MOUSEMOTION:
                for i, rect in enumerate(rects):
                    if rect.collidepoint(evento.pos):
                        seleccion = i

            if (
                evento.type == pygame.MOUSEBUTTONDOWN
                and evento.button == 1
            ):
                for i, rect in enumerate(rects):
                    if rect.collidepoint(evento.pos):
                        seleccion = i
                        return acciones[seleccion]

        # Dibujo del menú.
        pantalla.fill(NEGRO)

        titulo = fuente_titulo.render("PONG", True, BLANCO)
        pantalla.blit(
            titulo, titulo.get_rect(center=(ANCHO // 2, ALTO // 3))
        )

        for i, opcion in enumerate(opciones):
            color = BLANCO if i == seleccion else GRIS
            texto = fuente_opcion.render(opcion, True, color)
            pantalla.blit(
                texto,
                texto.get_rect(
                    center=(ANCHO // 2, ALTO // 2 + 40 + i * 70)
                ),
            )

        pista = fuente_pista.render(
            "W/S o flechas para elegir - Enter o clic para confirmar",
            True,
            GRIS,
        )
        pantalla.blit(
            pista, pista.get_rect(center=(ANCHO // 2, ALTO - 45))
        )

        pygame.display.flip()


def mostrar_instrucciones(pantalla, reloj):
    """Muestra las instrucciones del juego. Devuelve "menu" o "salir"."""
    fuente_titulo = pygame.font.Font(None, 80)
    fuente_texto = pygame.font.Font(None, 32)
    fuente_pista = pygame.font.Font(None, 26)

    lineas = [
        "Jugador 1 (izquierda): W para subir, S para bajar",
        "Jugador 2 (derecha): Flechas arriba y abajo",
        "",
        "Devuelve la pelota con tu paleta.",
        "Si la pelota pasa tu borde, el rival anota un punto.",
        "",
        "ESC durante la partida: volver al menú",
    ]

    while True:
        reloj.tick(FPS)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN and evento.key in (
                pygame.K_ESCAPE,
                pygame.K_RETURN,
                pygame.K_KP_ENTER,
                pygame.K_SPACE,
            ):
                return "menu"
            if (
                evento.type == pygame.MOUSEBUTTONDOWN
                and evento.button == 1
            ):
                return "menu"

        pantalla.fill(NEGRO)

        titulo = fuente_titulo.render("Instrucciones", True, BLANCO)
        pantalla.blit(
            titulo, titulo.get_rect(center=(ANCHO // 2, 110))
        )

        for i, linea in enumerate(lineas):
            texto = fuente_texto.render(linea, True, BLANCO)
            pantalla.blit(
                texto,
                texto.get_rect(center=(ANCHO // 2, 185 + i * 44)),
            )

        pista = fuente_pista.render(
            "ESC, Enter o clic para volver", True, GRIS
        )
        pantalla.blit(
            pista, pista.get_rect(center=(ANCHO // 2, ALTO - 45))
        )

        pygame.display.flip()


def mover_paletas(teclas, paleta_izquierda, paleta_derecha):
    """Mueve las paletas según las teclas presionadas y las mantiene en pantalla."""
    # Jugador 1: W y S.
    if teclas[pygame.K_w]:
        paleta_izquierda.y -= PALETA_VELOCIDAD
    if teclas[pygame.K_s]:
        paleta_izquierda.y += PALETA_VELOCIDAD

    # Jugador 2: flechas arriba y abajo.
    if teclas[pygame.K_UP]:
        paleta_derecha.y -= PALETA_VELOCIDAD
    if teclas[pygame.K_DOWN]:
        paleta_derecha.y += PALETA_VELOCIDAD

    # Evitar que las paletas salgan de la pantalla.
    paleta_izquierda.y = max(
        0, min(paleta_izquierda.y, ALTO - PALETA_ALTO)
    )
    paleta_derecha.y = max(
        0, min(paleta_derecha.y, ALTO - PALETA_ALTO)
    )


def mover_pelota(pelota, velocidad):
    """Desplaza la pelota según su velocidad actual."""
    pelota.x += velocidad[0]
    pelota.y += velocidad[1]


def detectar_colisiones(pelota, velocidad, paleta_izquierda, paleta_derecha):
    """Rebota la pelota y devuelve True si chocó con un borde o una paleta."""
    hubo_colision = False

    # Bordes superior e inferior.
    if pelota.top <= 0:
        pelota.top = 0
        velocidad[1] = abs(velocidad[1])
        hubo_colision = True
    elif pelota.bottom >= ALTO:
        pelota.bottom = ALTO
        velocidad[1] = -abs(velocidad[1])
        hubo_colision = True

    # Paletas. Se reposiciona la pelota para evitar rebotes múltiples.
    if velocidad[0] < 0 and pelota.colliderect(paleta_izquierda):
        pelota.left = paleta_izquierda.right
        velocidad[0] = abs(velocidad[0])
        hubo_colision = True
    elif velocidad[0] > 0 and pelota.colliderect(paleta_derecha):
        pelota.right = paleta_derecha.left
        velocidad[0] = -abs(velocidad[0])
        hubo_colision = True

    return hubo_colision


def reiniciar_pelota(pelota, velocidad, hacia_derecha):
    """Centra la pelota y le asigna una nueva dirección."""
    pelota.center = (ANCHO // 2, ALTO // 2)
    velocidad[0] = (
        PELOTA_VELOCIDAD_X if hacia_derecha else -PELOTA_VELOCIDAD_X
    )
    velocidad[1] = random.choice(
        (-PELOTA_VELOCIDAD_Y, PELOTA_VELOCIDAD_Y)
    )


def actualizar_marcador(pelota, velocidad, marcador):
    """Suma un punto si la pelota salió y devuelve True si se anotó."""
    if pelota.left > ANCHO:
        marcador[0] += 1
        reiniciar_pelota(pelota, velocidad, hacia_derecha=True)
        return True
    if pelota.right < 0:
        marcador[1] += 1
        reiniciar_pelota(pelota, velocidad, hacia_derecha=False)
        return True
    return False


def dibujar_juego(
    pantalla,
    paleta_izquierda,
    paleta_derecha,
    pelota,
    marcador,
    fuente_marcador,
    fuente_pista,
):
    """Dibuja todos los elementos de una partida."""
    pantalla.fill(NEGRO)

    # Línea divisoria vertical (segmentos).
    for y in range(0, ALTO, 36):
        pygame.draw.rect(
            pantalla, BLANCO, (ANCHO // 2 - 2, y, 4, 18)
        )

    # Paletas y pelota.
    pygame.draw.rect(pantalla, BLANCO, paleta_izquierda)
    pygame.draw.rect(pantalla, BLANCO, paleta_derecha)
    pygame.draw.rect(pantalla, BLANCO, pelota)

    # Marcadores.
    texto_izquierda = fuente_marcador.render(
        str(marcador[0]), True, BLANCO
    )
    texto_derecha = fuente_marcador.render(
        str(marcador[1]), True, BLANCO
    )
    pantalla.blit(
        texto_izquierda,
        texto_izquierda.get_rect(center=(ANCHO // 2 - 100, 55)),
    )
    pantalla.blit(
        texto_derecha,
        texto_derecha.get_rect(center=(ANCHO // 2 + 100, 55)),
    )

    pista = fuente_pista.render("ESC: volver al menú", True, GRIS)
    pantalla.blit(
        pista, pista.get_rect(center=(ANCHO // 2, ALTO - 25))
    )


def jugar_partida(pantalla, reloj, sonido_punto, sonido_colision):
    """Ejecuta una partida. Devuelve "menu" o "salir"."""
    fuente_marcador = pygame.font.Font(None, 80)
    fuente_pista = pygame.font.Font(None, 26)

    paleta_izquierda = pygame.Rect(
        PALETA_MARGEN,
        (ALTO - PALETA_ALTO) // 2,
        PALETA_ANCHO,
        PALETA_ALTO,
    )
    paleta_derecha = pygame.Rect(
        ANCHO - PALETA_MARGEN - PALETA_ANCHO,
        (ALTO - PALETA_ALTO) // 2,
        PALETA_ANCHO,
        PALETA_ALTO,
    )

    pelota = pygame.Rect(0, 0, PELOTA_TAMANO, PELOTA_TAMANO)
    velocidad = [PELOTA_VELOCIDAD_X, PELOTA_VELOCIDAD_Y]
    marcador = [0, 0]

    reiniciar_pelota(
        pelota, velocidad, random.choice((True, False))
    )

    while True:
        reloj.tick(FPS)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if (
                evento.type == pygame.KEYDOWN
                and evento.key == pygame.K_ESCAPE
            ):
                return "menu"

        teclas = pygame.key.get_pressed()
        mover_paletas(teclas, paleta_izquierda, paleta_derecha)
        mover_pelota(pelota, velocidad)

        if detectar_colisiones(
            pelota, velocidad, paleta_izquierda, paleta_derecha
        ):
            sonido_colision.play()

        if actualizar_marcador(pelota, velocidad, marcador):
            sonido_punto.play()

        dibujar_juego(
            pantalla,
            paleta_izquierda,
            paleta_derecha,
            pelota,
            marcador,
            fuente_marcador,
            fuente_pista,
        )
        pygame.display.flip()


def main():
    """Inicializa Pygame y controla el menú, las instrucciones y las partidas."""
    pygame.init()
    pygame.mixer.init()

    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Pong")
    reloj = pygame.time.Clock()

    carpeta = os.path.dirname(os.path.abspath(__file__))
    sonido_punto = pygame.mixer.Sound(
        os.path.join(carpeta, SONIDO_PUNTO)
    )
    sonido_colision = pygame.mixer.Sound(
        os.path.join(carpeta, SONIDO_COLISION)
    )

    ejecutando = True
    while ejecutando:
        opcion = mostrar_menu(pantalla, reloj)

        if opcion == "jugar":
            resultado = jugar_partida(
                pantalla, reloj, sonido_punto, sonido_colision
            )
            if resultado == "salir":
                ejecutando = False
        elif opcion == "instrucciones":
            if mostrar_instrucciones(pantalla, reloj) == "salir":
                ejecutando = False
        else:
            ejecutando = False

    pygame.quit()


if __name__ == "__main__":
    main()
