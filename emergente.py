import pygame
from Ayudas import *

pygame.font.init()

class Ventanaemergente:
    show = False
    size = VECTOR(520, 250)
    coord = VECTOR(ANCHO // 2 - 260, ALTO // 2 - 125)
    titulo = 'Instrucciones'
    mensaje = 'Usa flechas y Espacio para saltar.'

def emergente(emergente, boton):
    font_titulo = pygame.font.SysFont("Arial", 22, bold=True)
    font_msg = pygame.font.SysFont("Arial", 16)
    font_btn = pygame.font.SysFont("Arial", 18, bold=True)

    aceptar = pygame.Rect(
        emergente.coord.x + (emergente.size.x - 110) // 2,
        emergente.coord.y + emergente.size.y - 45,
        110,
        32
    )

    for evento in ayudas.EVENTOS:
        if evento.type == pygame.MOUSEBUTTONDOWN and emergente.show:
            mouse_pos = pygame.mouse.get_pos()
            if aceptar.collidepoint(mouse_pos):
                emergente.show = False
                boton.click = False

    if emergente.show:
        pygame.draw.rect(ventana, honeydew3, (emergente.coord.x, emergente.coord.y, emergente.size.x, emergente.size.y), border_radius=8)
        pygame.draw.rect(ventana, negro, (emergente.coord.x, emergente.coord.y, emergente.size.x, emergente.size.y), 2, border_radius=8)

        titulo = font_titulo.render(emergente.titulo, True, negro)
        ventana.blit(titulo, (emergente.coord.x + (emergente.size.x - titulo.get_width()) // 2, emergente.coord.y + 15))

        lineas = emergente.mensaje.split("\n")
        for i, linea in enumerate(lineas):
            menssage = font_msg.render(linea, True, negro)
            ventana.blit(menssage, (emergente.coord.x + (emergente.size.x - menssage.get_width()) // 2, emergente.coord.y + 55 + i * 24))

        mouse_pos = pygame.mouse.get_pos()
        button_color = dodgerblue2 if aceptar.collidepoint(mouse_pos) else VerdePrimavera

        pygame.draw.rect(ventana, button_color, aceptar, border_radius=5)
        pygame.draw.rect(ventana, negro, aceptar, 2, border_radius=5)

        boton_aceptar = font_btn.render("Aceptar", True, blanco)
        ventana.blit(
            boton_aceptar,
            (
                aceptar.centerx - boton_aceptar.get_width() // 2,
                aceptar.centery - boton_aceptar.get_height() // 2
            )
        )