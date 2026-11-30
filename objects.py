import pygame
from pygame.sprite import Sprite
from Ayudas import *

def dibujar_respaldo(tipo, ancho, alto):
    superficie = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    if tipo == 'burger':
        # Pan superior
        pygame.draw.ellipse(superficie, (217, 119, 6), (2, 2, ancho - 4, alto // 2))
        # Lechuga
        pygame.draw.rect(superficie, (34, 197, 94), (1, alto // 2 - 2, ancho - 2, 6), border_radius=3)
        # Carne
        pygame.draw.rect(superficie, (120, 53, 15), (3, alto // 2 + 4, ancho - 6, 8), border_radius=4)
        # Pan inferior
        pygame.draw.rect(superficie, (217, 119, 6), (3, alto // 2 + 12, ancho - 6, 8), border_radius=3)
    elif tipo == 'corazon_verde':
        r = ancho // 4
        pygame.draw.circle(superficie, (34, 197, 94), (ancho // 3, alto // 3), r)
        pygame.draw.circle(superficie, (34, 197, 94), (2 * ancho // 3, alto // 3), r)
        puntos = [(3, alto // 3 + 2), (ancho - 3, alto // 3 + 2), (ancho // 2, alto - 3)]
        pygame.draw.polygon(superficie, (34, 197, 94), puntos)
    return superficie

def objecto(objecto):
    sprite = Sprite()
    ancho = int(objecto.size.x)
    alto = int(objecto.size.y)
    try:
        imagen = pygame.image.load(objecto.imagen).convert_alpha()
        sprite.image = pygame.transform.scale(imagen, (ancho, alto))
    except Exception:
        tipo = getattr(objecto, 'tipo_fallback', 'burger')
        sprite.image = dibujar_respaldo(tipo, ancho, alto)

    sprite.rect = sprite.image.get_rect()
    sprite.rect.center = (int(objecto.coord.x), int(objecto.coord.y))
    objecto.sprite = sprite

def girar(objecto, angulo):
    objecto.angulo += angulo
    rotado = pygame.transform.rotate(objecto.sprite.image, objecto.angulo)
    rect = rotado.get_rect(center=(int(objecto.coord.x), int(objecto.coord.y)))
    objecto.sprite.rect = rect
    ventana.blit(rotado, rect)

def moverDerechaIzquierda(objecto):
    objecto.coord.x -= objecto.velocidad.x
    if objecto.coord.x < 0:
        objecto.coord.x = ANCHO
    rect = objecto.sprite.image.get_rect(center=(int(objecto.coord.x), int(objecto.coord.y)))
    objecto.sprite.rect = rect
    ventana.blit(objecto.sprite.image, rect)

def moverYgirar(objecto, angulo):
    objecto.coord.x -= objecto.velocidad.x
    if objecto.coord.x < 0:
        objecto.coord.x = ANCHO
    girar(objecto, angulo)

def rebotar(objecto, limiteInferior, limiteSuperior, posy):
    if objecto.coord.x < 0:
        objecto.coord.x = ANCHO
        objecto.coord.y = posy

    if objecto.coord.y < limiteInferior:
        objecto.velocidad.y *= -1
    if objecto.coord.y > limiteSuperior:
        objecto.velocidad.y *= -1

    objecto.coord.x -= objecto.velocidad.x
    objecto.coord.y += objecto.velocidad.y

    rect = objecto.sprite.image.get_rect(center=(int(objecto.coord.x), int(objecto.coord.y)))
    objecto.sprite.rect = rect
    ventana.blit(objecto.sprite.image, rect)

def colisionan(objeto1, objeto2):
    r1 = objeto1.sprite.rect.inflate(-14, -14)
    r2 = objeto2.sprite.rect.inflate(-8, -8)
    return r1.colliderect(r2)