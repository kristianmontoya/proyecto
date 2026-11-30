import pygame
import sys
from Ayudas import *
from Ventanita import *

if __name__ == "__main__":
    while True:
        ayudas.EVENTOS = pygame.event.get()
        for evento in ayudas.EVENTOS:
            if evento.type == QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == KEYDOWN:
                if evento.key == K_ESCAPE:
                    if ayudas.ESTADO == 'menu':
                        pygame.quit()
                        sys.exit()
                    else:
                        ayudas.ESTADO = 'menu'

                elif ayudas.ESTADO == 'menu' and not PopupInstrucciones.show:
                    if evento.key == K_BACKSPACE:
                        ayudas.NOMBRE_JUGADOR = ayudas.NOMBRE_JUGADOR[:-1]
                    elif evento.key == K_RETURN:
                        nombre_limpio = ayudas.NOMBRE_JUGADOR.strip()
                        if len(nombre_limpio) >= 2:
                            ayudas.ERROR_NOMBRE = ""
                            reiniciar_juego()
                            ayudas.ESTADO = 'intro_nivel'
                        else:
                            ayudas.ERROR_NOMBRE = "Error: ingresa un nombre valido (minimo 2 letras)."
                    else:
                        if len(ayudas.NOMBRE_JUGADOR) < 16 and evento.unicode.isprintable():
                            ayudas.NOMBRE_JUGADOR += evento.unicode

            if evento.type == pygame.KEYUP:
                if evento.key == pygame.K_RIGHT:
                    ayudas.ACCION = 'pausado_derecha'
                if evento.key == pygame.K_LEFT:
                    ayudas.ACCION = 'pausado_izquierda'

        ventana.fill(BLANCO)
        verVentanita()
        pygame.display.update()
        RELOJ.tick(FPS)