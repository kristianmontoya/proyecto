import pygame
from Ayudas import *

pygame.font.init()

def boton(boton):
    if boton.borde:
        boton.boton = pygame.draw.rect(
            ventana,
            NEGRO,
            (boton.coord.x - 2, boton.coord.y - 2, boton.size.x + 4, boton.size.y + 4),
            0
        )
    else:
        pygame.draw.line(ventana, BLANCO, (boton.coord.x - 2, boton.coord.y - 2), (boton.coord.x + boton.size.x, boton.coord.y - 2), 2)
        pygame.draw.line(ventana, BLANCO, (boton.coord.x - 2, boton.coord.y - 2), (boton.coord.x - 2, boton.coord.y + boton.size.y), 2)
        pygame.draw.line(ventana, NEGRO, (boton.coord.x, boton.coord.y + boton.size.y), (boton.coord.x + boton.size.x, boton.coord.y + boton.size.y), 2)
        pygame.draw.line(ventana, NEGRO, (boton.coord.x + boton.size.x, boton.coord.y), (boton.coord.x + boton.size.x, boton.coord.y + boton.size.y), 2)

    boton.boton = pygame.draw.rect(
        ventana,
        boton.colorInactivo,
        (boton.coord.x, boton.coord.y, boton.size.x, boton.size.y),
        0
    )

    mouse_pos = pygame.mouse.get_pos()
    button_color = boton.colorActivo if boton.boton.collidepoint(mouse_pos) else boton.colorInactivo
    pygame.draw.rect(ventana, button_color, boton.boton)

    if boton.tipo == 'system':
        letra = pygame.font.SysFont(boton.font, boton.fontSize, bold=True)
    else:
        letra = obtenerFuente(boton.font, boton.fontSize)

    contenido = letra.render(boton.texto, True, boton.colorTexto)
    ventana.blit(
        contenido,
        (
            boton.boton.left + (boton.size.x / 2 - contenido.get_width() / 2),
            boton.boton.top + (boton.size.y / 2 - contenido.get_height() / 2)
        )
    )

def botonImagen(boton):
    imagen = pygame.transform.scale(boton.imagen, (int(boton.size.x), int(boton.size.y)))
    surface = pygame.Surface((int(boton.size.x), int(boton.size.y)))
    surface.blit(imagen, (0, 0))
    boton.boton = surface.get_rect(topleft=(boton.coord.x, boton.coord.y))
    ventana.blit(surface, boton.boton)

def click(boton):
    boton.click = False
    if boton.boton is None:
        return False
    for evento in ayudas.EVENTOS:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if boton.boton.collidepoint(evento.pos):
                boton.click = True
    return boton.click