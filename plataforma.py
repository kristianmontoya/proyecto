import pygame
from Ayudas import *

def Plataforma(plataforma):
    surface = pygame.Surface((int(plataforma.size.x), int(plataforma.size.y)))
    surface.fill(plataforma.color)

    sprite = pygame.sprite.Sprite()
    sprite.image = surface
    sprite.rect = sprite.image.get_rect()
    sprite.rect.x = int(plataforma.coord.x)
    sprite.rect.y = int(plataforma.coord.y)

    plataforma.sprite = sprite