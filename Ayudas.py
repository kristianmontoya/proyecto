import pygame
from pygame.locals import *

pygame.init()
pygame.font.init()

FPS = 30
RELOJ = pygame.time.Clock()
ventana = pygame.display.set_mode((700, 400))
pygame.display.set_caption("NutriHero - Fit Glotón (PPI)")
ANCHO, ALTO = size = ventana.get_size()

class ayudas:
    EVENTOS = []
    JUEGO_ACTIVOS = True
    ACCION = 'ninguna'
    ESTADO = 'menu'          # 'menu', 'intro_nivel', 'jugando', 'ganaste', 'perdiste', 'historial'
    TIEMPO_INTRO = 0
    NOMBRE_JUGADOR = ''
    ERROR_NOMBRE = ''
    PUNTAJE = 0
    VIDAS = 3
    NIVEL = 1
    GUARDADO = False

# Paleta de colores
NEGRO = negro = (0, 0, 0)
BLANCO = blanco = (255, 255, 255)
VerdePrimavera = (0, 139, 69)
CIAN = (0, 238, 238)
azulAceroClaro = (176, 196, 222)
NARANJA = (255, 128, 0)
LIGHGOLDEN = (250, 250, 210)
verdeOscuro = (0, 139, 0)
AMARILLO = (255, 255, 0)
ROJO = (220, 38, 38)
honeydew3 = (193, 205, 193)
dodgerblue2 = (28, 134, 238)

FONT1 = "SYNNovaVFGX.ttf"
FONT2 = "BrassMono-Bold.ttf"

def obtenerFuente(nombre_fuente, tamano):
    try:
        return pygame.font.Font('./Fonts/' + nombre_fuente, tamano)
    except Exception:
        return pygame.font.SysFont("Arial", tamano, bold=True)

class Nombre:
    texto = "press Space to PAUSE"
    letra = FONT1
    color = NARANJA
    X = 100
    Y = 50
    size = 40
    parpadear = False
    parpadeo = 0
    tiempo = 0

def ponerTexto(texto):
    tipoLetra = obtenerFuente(texto.letra, texto.size)
    ventana.blit(tipoLetra.render(str(texto.texto), True, texto.color), (texto.coord.x, texto.coord.y))

def textoTemporal(texto, tiempo):
    seconds = (pygame.time.get_ticks() - texto.inicio) / 1000
    if seconds < tiempo:
        ponerTexto(texto)

def TextoIntermit(texto):
    for event in ayudas.EVENTOS:
        if event.type == texto.BLINK_EVENTO:
            texto.blink_on = not texto.blink_on
    if texto.blink_on:
        ponerTexto(texto)

def textoTemporalIntermit(texto, tiempo):
    seconds = (pygame.time.get_ticks() - texto.inicio) / 1000
    if seconds < tiempo:
        TextoIntermit(texto)

def desplazarFondo(fondo, velocidad=2):
    ventana.blit(fondo.imagen, (fondo.posicion, 0))
    ventana.blit(fondo.imagen, (fondo.ancho + fondo.posicion, 0))
    fondo.posicion -= velocidad
    if abs(fondo.posicion) >= fondo.ancho:
        fondo.posicion = 0

VECTOR = pygame.math.Vector2
SPRITES = pygame.sprite.Group()
PLATAFORMAS = pygame.sprite.Group()
GRAVEDAD = 0.5
FRICCION = 0.12