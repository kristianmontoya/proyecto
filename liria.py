import pygame
from ParsonsPr import *

class Liria:
    sprite = None
    imagen = './Imagenes/Parsons/Run (1).png'
    size = VECTOR((56, 110))
    coord = VECTOR((100, 100))
    velocidad = VECTOR((0, 0))
    indice = 0
    movimientos = []
    saltando = False
    entierra = False

jugador(Liria)

ANCHO_LIRIA, ALTO_LIRIA = int(Liria.size.x), int(Liria.size.y)

def cargar_lista_sprites(patron, cantidad):
    lista = []
    for i in range(1, cantidad + 1):
        ruta = f'./Imagenes/Parsons/{patron} ({i}).png'
        img = pygame.transform.scale(pygame.image.load(ruta).convert_alpha(), (ANCHO_LIRIA, ALTO_LIRIA))
        lista.append(img)
    return lista

# 0: caminar_derecha, 1: caminar_izquierda
caminar_derecha = cargar_lista_sprites('Run', 20)
caminar_izquierda = [pygame.transform.flip(s, True, False) for s in caminar_derecha]
Liria.movimientos.append(caminar_derecha)
Liria.movimientos.append(caminar_izquierda)

# 2: inactivo_derecha, 3: inactivo_izquierda
inactivo_derecha = cargar_lista_sprites('Idle', 16)
inactivo_izquierda = [pygame.transform.flip(s, True, False) for s in inactivo_derecha]
Liria.movimientos.append(inactivo_derecha)
Liria.movimientos.append(inactivo_izquierda)

# 4: saltar_derecha, 5: saltar_izquierda
saltar_derecha = cargar_lista_sprites('Jump', 30)
saltar_izquierda = [pygame.transform.flip(s, True, False) for s in saltar_derecha]
Liria.movimientos.append(saltar_derecha)
Liria.movimientos.append(saltar_izquierda)