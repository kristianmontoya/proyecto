import pygame
from pygame.sprite import Sprite
from Ayudas import *
from plataforma import *

def jugador(jugador):
    sprite = Sprite()
    imagen = pygame.image.load(jugador.imagen).convert_alpha()
    sprite.image = pygame.transform.scale(imagen, (int(jugador.size.x), int(jugador.size.y)))
    sprite.rect = sprite.image.get_rect()
    sprite.rect.x = int(jugador.coord.x)
    sprite.rect.y = int(jugador.coord.y)
    jugador.sprite = sprite

def mover(jugador, vel_mapa=0):
    Variacion = VECTOR((0, 0))
    teclas = pygame.key.get_pressed()

    # Movimiento horizontal
    if teclas[K_RIGHT] or teclas[K_d]:
        Variacion.x += 5
        ayudas.ACCION = 'pausado_derecha'
        if not jugador.entierra:
            cargarAnimaciones(jugador, 0)
    elif teclas[K_LEFT] or teclas[K_a]:
        Variacion.x -= 5
        ayudas.ACCION = 'pausado_izquierda'
        if not jugador.entierra:
            cargarAnimaciones(jugador, 1)
    else:
        if not jugador.entierra:
            if ayudas.ACCION == 'pausado_izquierda':
                cargarAnimaciones(jugador, 3)
            else:
                cargarAnimaciones(jugador, 2)

    # Salto (soporta Espacio, Flecha Arriba, W o Shift)
    quiere_saltar = teclas[K_SPACE] or teclas[K_UP] or teclas[K_w] or teclas[K_RSHIFT] or teclas[K_LSHIFT]
    if quiere_saltar and not jugador.saltando and not jugador.entierra:
        jugador.velocidad.y = -16
        jugador.saltando = True
        jugador.entierra = True
    elif not quiere_saltar:
        jugador.saltando = False

    if jugador.entierra:
        if ayudas.ACCION == 'pausado_izquierda':
            cargarAnimaciones(jugador, 5)
        else:
            cargarAnimaciones(jugador, 4)

    # Gravedad
    jugador.velocidad.y += 1
    if jugador.velocidad.y > 12:
        jugador.velocidad.y = 12

    Variacion.y += jugador.velocidad.y

    sobre_plataforma_movil = False

    # Colisión con plataformas
    for Plataforma in PLATAFORMAS:
        es_piso_base = (Plataforma.rect.width >= ANCHO)

        if es_piso_base:
            # Piso principal sólido
            if Plataforma.rect.colliderect(
                jugador.sprite.rect.x,
                jugador.sprite.rect.y + Variacion.y,
                jugador.size.x,
                jugador.size.y
            ):
                if jugador.velocidad.y > 0:
                    Variacion.y = Plataforma.rect.top - jugador.sprite.rect.bottom
                    jugador.velocidad.y = 0
                    jugador.entierra = False
        else:
            # Plataformas móviles del mapa (aterrizaje desde arriba)
            pies_antes = jugador.sprite.rect.bottom
            pies_despues = pies_antes + Variacion.y
            cruce_horizontal = (
                jugador.sprite.rect.right - 10 > Plataforma.rect.left and
                jugador.sprite.rect.left + 10 < Plataforma.rect.right
            )
            if jugador.velocidad.y >= 0 and cruce_horizontal:
                if pies_antes <= Plataforma.rect.top + 10 and pies_despues >= Plataforma.rect.top:
                    Variacion.y = Plataforma.rect.top - pies_antes
                    jugador.velocidad.y = 0
                    jugador.entierra = False
                    sobre_plataforma_movil = True

    # Si está parado sobre una plataforma móvil, se mueve suavemente con el mapa
    if sobre_plataforma_movil:
        Variacion.x -= vel_mapa

    jugador.sprite.rect.x += int(Variacion.x)
    jugador.sprite.rect.y += int(Variacion.y)

    # Límites de pantalla
    if jugador.sprite.rect.left < 0:
        jugador.sprite.rect.left = 0
    elif jugador.sprite.rect.right > ANCHO:
        jugador.sprite.rect.right = ANCHO

    if jugador.sprite.rect.bottom >= ALTO:
        jugador.sprite.rect.bottom = ALTO
        jugador.velocidad.y = 0
        jugador.entierra = False

    # Sincronizar coordenadas centrales para colisiones con objetos
    jugador.coord.x = jugador.sprite.rect.centerx
    jugador.coord.y = jugador.sprite.rect.centery

def cargarAnimaciones(jugador, animacion):
    Animaciones = jugador.movimientos[animacion]
    jugador.indice = moverAnimaciones(Animaciones, jugador.indice)
    jugador.sprite.image = Animaciones[jugador.indice]

def moverAnimaciones(Animaciones, actual):
    if actual < len(Animaciones) - 1:
        actual += 1
    else:
        actual = 0
    return actual