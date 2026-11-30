import pygame
import random
from datetime import datetime
from Ayudas import *
from ParsonsPr import *
from liria import *
from plataforma import *
from objects import *
from boton import *
from emergente import *

ARCHIVO_PUNTAJES = "puntajes.txt"

# ================= PERSISTENCIA EN ARCHIVO PLANO (.TXT) =================
def guardar_partida(nombre, puntaje, nivel, resultado):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    linea = f"{fecha} | Jugador: {nombre} | Puntaje: {puntaje} | Nivel: {nivel} | Estado: {resultado}\n"
    with open(ARCHIVO_PUNTAJES, "a", encoding="utf-8") as archivo:
        archivo.write(linea)

def leer_puntajes():
    try:
        with open(ARCHIVO_PUNTAJES, "r", encoding="utf-8") as archivo:
            lineas = [l.strip() for l in archivo.readlines() if l.strip()]
            return lineas[-6:]
    except FileNotFoundError:
        return []

# ================= FONDOS =================
class FONDO1:
    fondo = pygame.image.load('./Imagenes/Fondosuwu/lero_lero.jpeg').convert_alpha()
    imagen = pygame.transform.scale(fondo, (ANCHO, ALTO))
    ancho = imagen.get_rect().size[0]
    posicion = 0

class FONDO2:
    fondo = pygame.image.load('./Imagenes/Fondosuwu/Arctic_Mountain_Background.png').convert_alpha()
    imagen = pygame.transform.scale(fondo, (ANCHO, ALTO))
    ancho = imagen.get_rect().size[0]
    posicion = 0

# ================= PLATAFORMAS (PISO BASE + PLATAFORMAS MÓVILES DEL MAPA) =================
class PisoPrincipal:
    sprite = None
    color = VerdePrimavera
    size = VECTOR((ANCHO, 25))
    coord = VECTOR((0, ALTO - 25))

Plataforma(PisoPrincipal)
PLATAFORMAS.add(PisoPrincipal.sprite)

PLATAFORMAS_MOVILES = []

def crear_plataformas_moviles():
    PLATAFORMAS_MOVILES.clear()
    PLATAFORMAS.empty()
    PLATAFORMAS.add(PisoPrincipal.sprite)

    configuraciones = [
        (730, 265, 150, NARANJA),
        (980, 200, 145, NARANJA),
        (1240, 255, 160, NARANJA),
        (1500, 190, 145, NARANJA),
    ]
    for x, y, ancho_p, col in configuraciones:
        class PlatTemp:
            sprite = None
            color = col
            size = VECTOR((ancho_p, 18))
            coord = VECTOR((x, y))
        Plataforma(PlatTemp)
        PLATAFORMAS.add(PlatTemp.sprite)
        PLATAFORMAS_MOVILES.append(PlatTemp.sprite)

def actualizar_plataformas_moviles(vel_plat):
    for plat in PLATAFORMAS_MOVILES:
        plat.rect.x -= vel_plat
        if plat.rect.right < 0:
            max_derecha = max(p.rect.right for p in PLATAFORMAS_MOVILES)
            plat.rect.x = max(ANCHO + 40, max_derecha + random.randint(100, 165))
            plat.rect.y = random.choice([185, 215, 245, 270])

crear_plataformas_moviles()
SPRITES.add(Liria.sprite)

# ================= OBJETOS SALUDABLES Y OBSTÁCULOS =================
class FresitaSalvaje:
    sprite = None
    imagen = './Imagenes/Objectsi/strawberry.png'
    size = VECTOR((40, 40))
    coord = VECTOR((650, 230))
    velocidad = VECTOR((4, 0))
    angulo = 0

objecto(FresitaSalvaje)

class FresitaSalvaje2:
    sprite = None
    imagen = './Imagenes/Objectsi/strawberry.png'
    size = VECTOR((40, 40))
    coord = VECTOR((480, 140))
    velocidad = VECTOR((4, 3))
    angulo = 0

objecto(FresitaSalvaje2)

class FresitaSalvaje3:
    sprite = None
    imagen = './Imagenes/Objectsi/strawberry.png'
    size = VECTOR((40, 40))
    coord = VECTOR((850, 155))
    velocidad = VECTOR((3, 0))
    angulo = 0

objecto(FresitaSalvaje3)

# Nuevo ítem: Corazón verde (+1 vida extra)
class CorazonVerde:
    sprite = None
    imagen = './Imagenes/Objectsi/corazon_verde.png'
    tipo_fallback = 'corazon_verde'
    size = VECTOR((38, 38))
    coord = VECTOR((1250, 165))
    velocidad = VECTOR((3, 0))
    angulo = 0

objecto(CorazonVerde)

# Obstáculos no saludables: Hamburguesas (-1 vida)
class Hamburguesa1:
    sprite = None
    imagen = './Imagenes/Objectsi/burger.png'
    tipo_fallback = 'burger'
    size = VECTOR((46, 46))
    coord = VECTOR((720, 330))
    velocidad = VECTOR((5, 0))
    angulo = 0

objecto(Hamburguesa1)

class Hamburguesa2:
    sprite = None
    imagen = './Imagenes/Objectsi/burger.png'
    tipo_fallback = 'burger'
    size = VECTOR((46, 46))
    coord = VECTOR((1040, 330))
    velocidad = VECTOR((6, 0))
    angulo = 0

objecto(Hamburguesa2)

# ================= BOTONES Y VENTANA EMERGENTE =================
class BotonJugar:
    boton = None
    click = False
    texto = 'Jugar'
    font = 'Arial'
    fontSize = 18
    colorInactivo = VerdePrimavera
    colorActivo = verdeOscuro
    colorTexto = BLANCO
    coord = VECTOR(130, 265)
    size = VECTOR(130, 42)
    borde = True
    tipo = 'system'

class BotonInstrucciones:
    boton = None
    click = False
    texto = 'Instrucciones'
    font = 'Arial'
    fontSize = 18
    colorInactivo = dodgerblue2
    colorActivo = (20, 100, 190)
    colorTexto = BLANCO
    coord = VECTOR(285, 265)
    size = VECTOR(145, 42)
    borde = True
    tipo = 'system'

class BotonHistorial:
    boton = None
    click = False
    texto = 'Puntajes (.txt)'
    font = 'Arial'
    fontSize = 18
    colorInactivo = NARANJA
    colorActivo = (210, 100, 0)
    colorTexto = BLANCO
    coord = VECTOR(455, 265)
    size = VECTOR(145, 42)
    borde = True
    tipo = 'system'

class BotonVolver:
    boton = None
    click = False
    texto = 'Volver al Menu'
    font = 'Arial'
    fontSize = 18
    colorInactivo = dodgerblue2
    colorActivo = (20, 100, 190)
    colorTexto = BLANCO
    coord = VECTOR(265, 325)
    size = VECTOR(170, 42)
    borde = True
    tipo = 'system'

class BotonReintentar:
    boton = None
    click = False
    texto = 'Jugar de Nuevo'
    font = 'Arial'
    fontSize = 18
    colorInactivo = VerdePrimavera
    colorActivo = verdeOscuro
    colorTexto = BLANCO
    coord = VECTOR(160, 290)
    size = VECTOR(170, 42)
    borde = True
    tipo = 'system'

class BotonMenuFin:
    boton = None
    click = False
    texto = 'Menu Principal'
    font = 'Arial'
    fontSize = 18
    colorInactivo = dodgerblue2
    colorActivo = (20, 100, 190)
    colorTexto = BLANCO
    coord = VECTOR(370, 290)
    size = VECTOR(170, 42)
    borde = True
    tipo = 'system'

class PopupInstrucciones:
    show = False
    size = VECTOR(570, 250)
    coord = VECTOR(ANCHO // 2 - 285, ALTO // 2 - 125)
    titulo = 'COMO JUGAR NUTRIHERO'
    mensaje = (
        "1. Muevete con Flechas Izquierda/Derecha (o A/D) y salta con Espacio.\n"
        "2. Recoge fresas (+2 pts) y corazones verdes (+1 vida extra).\n"
        "3. Esquiva las hamburguesas o perderas 1 vida.\n"
        "4. Llega a 40 puntos para pasar al Nivel 2 y a 100 puntos para ganar."
    )

# ================= REINICIAR PARTIDA =================
def reiniciar_juego():
    ayudas.PUNTAJE = 0
    ayudas.VIDAS = 3
    ayudas.NIVEL = 1
    ayudas.GUARDADO = False
    ayudas.TIEMPO_INTRO = pygame.time.get_ticks()

    crear_plataformas_moviles()

    Liria.sprite.rect.x = 80
    Liria.sprite.rect.y = 265
    Liria.velocidad = VECTOR((0, 0))
    Liria.entierra = False

    FresitaSalvaje.coord = VECTOR((650, 230))
    FresitaSalvaje.velocidad = VECTOR((4, 0))
    FresitaSalvaje2.coord = VECTOR((480, 140))
    FresitaSalvaje2.velocidad = VECTOR((4, 3))
    FresitaSalvaje3.coord = VECTOR((850, 155))
    FresitaSalvaje3.velocidad = VECTOR((3, 0))

    CorazonVerde.coord = VECTOR((1250, 165))
    CorazonVerde.velocidad = VECTOR((3, 0))

    Hamburguesa1.coord = VECTOR((720, 330))
    Hamburguesa1.velocidad = VECTOR((5, 0))
    Hamburguesa2.coord = VECTOR((1040, 330))
    Hamburguesa2.velocidad = VECTOR((6, 0))

# ================= PANTALLA INTERMEDIA: TEXTO EN FONDO BLANCO + CONTADOR 3 AL 0 =================
def pantalla_intro_nivel():
    ventana.fill(BLANCO)
    transcurrido = (pygame.time.get_ticks() - ayudas.TIEMPO_INTRO) / 1000.0

    f_nivel = pygame.font.SysFont("Arial", 32, bold=True)
    f_desc = pygame.font.SysFont("Arial", 18, bold=True)
    f_contador = pygame.font.SysFont("Arial", 95, bold=True)
    f_listo = pygame.font.SysFont("Arial", 20, bold=True)

    if ayudas.NIVEL == 1:
        titulo_nivel = f"NIVEL 1 — ¡BIENVENIDO {ayudas.NOMBRE_JUGADOR.upper()}!"
        texto_nivel = "Recoge fresas (+2 pts), corazones verdes (+1 vida) y esquiva hamburguesas"
    else:
        titulo_nivel = "¡NIVEL 2 — DESAFÍO EN LA MONTAÑA!"
        texto_nivel = "Aumenta la velocidad: llega a 100 puntos para ganar"

    if transcurrido < 2.0:
        t1 = f_nivel.render(titulo_nivel, True, VerdePrimavera)
        t2 = f_desc.render(texto_nivel, True, NEGRO)
        ventana.blit(t1, (ANCHO // 2 - t1.get_width() // 2, ALTO // 2 - 45))
        ventana.blit(t2, (ANCHO // 2 - t2.get_width() // 2, ALTO // 2 + 10))
    elif transcurrido < 6.0:
        numero = 3 - int(transcurrido - 2.0)
        t_encabezado = f_listo.render(f"Nivel {ayudas.NIVEL} inicia en...", True, NEGRO)
        color_num = VerdePrimavera if numero == 0 else NARANJA
        t_num = f_contador.render(str(numero), True, color_num)

        ventana.blit(t_encabezado, (ANCHO // 2 - t_encabezado.get_width() // 2, 75))
        ventana.blit(t_num, (ANCHO // 2 - t_num.get_width() // 2, ALTO // 2 - 45))
    else:
        ayudas.ESTADO = 'jugando'

# ================= PANTALLA 1: MENÚ PRINCIPAL =================
def pantalla_menu():
    desplazarFondo(FONDO1, 2)

    panel = pygame.Surface((620, 330), pygame.SRCALPHA)
    panel.fill((15, 23, 42, 200))
    ventana.blit(panel, (40, 35))

    f_titulo = obtenerFuente(FONT1, 34)
    f_sub = pygame.font.SysFont("Arial", 17, bold=True)
    f_lbl = pygame.font.SysFont("Arial", 16, bold=True)
    f_err = pygame.font.SysFont("Arial", 14, bold=True)

    t_tit = f_titulo.render("NUTRIHERO: FIT GLOTON", True, AMARILLO)
    ventana.blit(t_tit, (ANCHO // 2 - t_tit.get_width() // 2, 55))

    t_sub = f_sub.render("Corre, salta y decide por tus habitos saludables", True, BLANCO)
    ventana.blit(t_sub, (ANCHO // 2 - t_sub.get_width() // 2, 102))

    t_lbl = f_lbl.render("Escribe tu nombre para comenzar:", True, CIAN)
    ventana.blit(t_lbl, (ANCHO // 2 - t_lbl.get_width() // 2, 145))

    caja_rect = pygame.Rect(ANCHO // 2 - 160, 175, 320, 38)
    pygame.draw.rect(ventana, BLANCO, caja_rect, border_radius=6)
    pygame.draw.rect(ventana, AMARILLO, caja_rect, 2, border_radius=6)

    texto_mostrar = ayudas.NOMBRE_JUGADOR if ayudas.NOMBRE_JUGADOR else "Tu nombre aqui..."
    color_txt = NEGRO if ayudas.NOMBRE_JUGADOR else (130, 130, 130)
    t_nom = f_sub.render(texto_mostrar, True, color_txt)
    ventana.blit(t_nom, (caja_rect.x + 12, caja_rect.y + 9))

    if ayudas.ERROR_NOMBRE:
        t_err = f_err.render(ayudas.ERROR_NOMBRE, True, (255, 100, 100))
        ventana.blit(t_err, (ANCHO // 2 - t_err.get_width() // 2, 222))

    boton(BotonJugar)
    boton(BotonInstrucciones)
    boton(BotonHistorial)

    if not PopupInstrucciones.show:
        if click(BotonJugar):
            nombre_limpio = ayudas.NOMBRE_JUGADOR.strip()
            if len(nombre_limpio) < 2:
                ayudas.ERROR_NOMBRE = "Error: ingresa un nombre valido (minimo 2 letras)."
            else:
                ayudas.ERROR_NOMBRE = ""
                reiniciar_juego()
                ayudas.ESTADO = 'intro_nivel'

        if click(BotonInstrucciones):
            PopupInstrucciones.show = True

        if click(BotonHistorial):
            ayudas.ESTADO = 'historial'

    emergente(PopupInstrucciones, BotonInstrucciones)

# ================= PANTALLA 2: HISTORIAL DESDE ARCHIVO PLANO (.TXT) =================
def pantalla_historial():
    desplazarFondo(FONDO1, 2)
    panel = pygame.Surface((640, 340), pygame.SRCALPHA)
    panel.fill((15, 23, 42, 220))
    ventana.blit(panel, (30, 30))

    f_tit = pygame.font.SysFont("Arial", 22, bold=True)
    f_row = pygame.font.SysFont("Consolas", 13)

    t_tit = f_tit.render("HISTORIAL DE PARTIDAS GUARDADAS (puntajes.txt)", True, AMARILLO)
    ventana.blit(t_tit, (ANCHO // 2 - t_tit.get_width() // 2, 48))

    registros = leer_puntajes()
    if not registros:
        t_vacio = f_row.render("Aun no hay partidas guardadas en puntajes.txt.", True, BLANCO)
        ventana.blit(t_vacio, (ANCHO // 2 - t_vacio.get_width() // 2, 160))
    else:
        for idx, reg in enumerate(registros):
            t_reg = f_row.render(reg, True, BLANCO)
            ventana.blit(t_reg, (55, 95 + idx * 32))

    boton(BotonVolver)
    if click(BotonVolver):
        ayudas.ESTADO = 'menu'

# ================= PANTALLA 3: JUEGO PRINCIPAL (NIVELES 1 Y 2) =================
def pantalla_jugando():
    # El fondo avanza a vel_fondo y las plataformas un poco más lento (vel_plat)
    vel_fondo = 2 if ayudas.NIVEL == 1 else 3
    vel_plat = 1 if ayudas.NIVEL == 1 else 2

    if ayudas.NIVEL == 1:
        desplazarFondo(FONDO1, vel_fondo)
    else:
        desplazarFondo(FONDO2, vel_fondo)

    # Mover y dibujar plataformas
    actualizar_plataformas_moviles(vel_plat)
    for plat in PLATAFORMAS:
        ventana.blit(plat.image, plat.rect)

    # Barra superior HUD
    barra = pygame.Surface((ANCHO, 36), pygame.SRCALPHA)
    barra.fill((0, 0, 0, 165))
    ventana.blit(barra, (0, 0))

    f_hud = pygame.font.SysFont("Arial", 16, bold=True)
    meta = 40 if ayudas.NIVEL == 1 else 100
    txt_izq = f_hud.render(f"Jugador: {ayudas.NOMBRE_JUGADOR}  |  Nivel: {ayudas.NIVEL}/2", True, BLANCO)
    txt_der = f_hud.render(f"Puntos: {ayudas.PUNTAJE}/{meta}  |  Vidas: {ayudas.VIDAS}", True, AMARILLO)
    ventana.blit(txt_izq, (15, 9))
    ventana.blit(txt_der, (ANCHO - txt_der.get_width() - 15, 9))

    # Mover y dibujar personaje (sincronizado con vel_plat al pararse en plataformas)
    mover(Liria, vel_plat)
    for sprite in SPRITES:
        ventana.blit(sprite.image, sprite.rect)

    # Mover y dibujar fresas saludables (+2 pts)
    girar(FresitaSalvaje, 5)
    moverDerechaIzquierda(FresitaSalvaje)

    moverYgirar(FresitaSalvaje2, 5)
    rebotar(FresitaSalvaje2, 65, 260, 150)

    girar(FresitaSalvaje3, -5)
    moverDerechaIzquierda(FresitaSalvaje3)

    # Mover y dibujar Corazón Verde (+1 vida extra)
    moverDerechaIzquierda(CorazonVerde)

    # Mover y dibujar hamburguesas (-1 vida)
    moverDerechaIzquierda(Hamburguesa1)
    moverDerechaIzquierda(Hamburguesa2)

    # Colisiones con fresas (+2 puntos)
    if colisionan(Liria, FresitaSalvaje):
        ayudas.PUNTAJE += 2
        FresitaSalvaje.coord.x = ANCHO + random.randint(20, 120)
        FresitaSalvaje.coord.y = random.choice([175, 220, 310])

    if colisionan(Liria, FresitaSalvaje2):
        ayudas.PUNTAJE += 2
        FresitaSalvaje2.coord.x = ANCHO + random.randint(50, 180)
        FresitaSalvaje2.coord.y = 135

    if colisionan(Liria, FresitaSalvaje3):
        ayudas.PUNTAJE += 2
        FresitaSalvaje3.coord.x = ANCHO + random.randint(80, 220)
        FresitaSalvaje3.coord.y = random.choice([130, 165, 200])

    # Colisión con Corazón Verde (+1 vida extra, tope 5 vidas)
    if colisionan(Liria, CorazonVerde):
        if ayudas.VIDAS < 5:
            ayudas.VIDAS += 1
        CorazonVerde.coord.x = ANCHO + random.randint(450, 750)
        CorazonVerde.coord.y = random.choice([145, 180, 220])

    # Colisiones con hamburguesas (-1 vida)
    if colisionan(Liria, Hamburguesa1):
        ayudas.VIDAS -= 1
        Hamburguesa1.coord.x = ANCHO + random.randint(40, 160)

    if colisionan(Liria, Hamburguesa2):
        ayudas.VIDAS -= 1
        Hamburguesa2.coord.x = ANCHO + random.randint(170, 320)

    # Cambio a Nivel 2 al llegar a 40 puntos
    if ayudas.NIVEL == 1 and ayudas.PUNTAJE >= 40:
        ayudas.NIVEL = 2
        FresitaSalvaje.velocidad.x = 6
        FresitaSalvaje2.velocidad.x = 6
        FresitaSalvaje3.velocidad.x = 5
        CorazonVerde.velocidad.x = 4
        Hamburguesa1.velocidad.x = 7
        Hamburguesa2.velocidad.x = 8

        crear_plataformas_moviles()
        Liria.sprite.rect.x = 80
        Liria.sprite.rect.y = 265
        Hamburguesa1.coord.x = ANCHO + 90
        Hamburguesa2.coord.x = ANCHO + 300
        CorazonVerde.coord.x = ANCHO + 500

        ayudas.TIEMPO_INTRO = pygame.time.get_ticks()
        ayudas.ESTADO = 'intro_nivel'
        return

    # Condición de GANAR (100 puntos)
    if ayudas.PUNTAJE >= 100:
        if not ayudas.GUARDADO:
            guardar_partida(ayudas.NOMBRE_JUGADOR, ayudas.PUNTAJE, ayudas.NIVEL, "GANO")
            ayudas.GUARDADO = True
        ayudas.ESTADO = 'ganaste'

    # Condición de PERDER
    elif ayudas.VIDAS <= 0:
        if not ayudas.GUARDADO:
            guardar_partida(ayudas.NOMBRE_JUGADOR, ayudas.PUNTAJE, ayudas.NIVEL, "PERDIO")
            ayudas.GUARDADO = True
        ayudas.ESTADO = 'perdiste'

# ================= PANTALLA 4: GANASTE O PERDISTE =================
def pantalla_fin(gano):
    desplazarFondo(FONDO2 if gano else FONDO1, 2)
    panel = pygame.Surface((600, 310), pygame.SRCALPHA)
    panel.fill((15, 23, 42, 220))
    ventana.blit(panel, (50, 45))

    f_tit = pygame.font.SysFont("Arial", 30, bold=True)
    f_txt = pygame.font.SysFont("Arial", 17)
    f_sub = pygame.font.SysFont("Arial", 15, italic=True)

    if gano:
        t1 = f_tit.render("¡GANASTE EL JUEGO!", True, AMARILLO)
        t2 = f_txt.render(f"Felicitaciones {ayudas.NOMBRE_JUGADOR}, completaste los 2 niveles.", True, BLANCO)
        t3 = f_sub.render("Elegir alimentos saludables y mantenerte activo te da energia.", True, CIAN)
    else:
        t1 = f_tit.render("JUEGO TERMINADO (PERDISTE)", True, (255, 110, 110))
        t2 = f_txt.render(f"Buen intento {ayudas.NOMBRE_JUGADOR}, te quedaste sin vidas.", True, BLANCO)
        t3 = f_sub.render("Intentalo de nuevo: cada decision saludable suma en tu camino.", True, CIAN)

    t4 = f_txt.render(f"Puntaje final: {ayudas.PUNTAJE} pts (Guardado en puntajes.txt)", True, BLANCO)

    ventana.blit(t1, (ANCHO // 2 - t1.get_width() // 2, 70))
    ventana.blit(t2, (ANCHO // 2 - t2.get_width() // 2, 130))
    ventana.blit(t3, (ANCHO // 2 - t3.get_width() // 2, 170))
    ventana.blit(t4, (ANCHO // 2 - t4.get_width() // 2, 215))

    boton(BotonReintentar)
    boton(BotonMenuFin)

    if click(BotonReintentar):
        reiniciar_juego()
        ayudas.ESTADO = 'intro_nivel'

    if click(BotonMenuFin):
        ayudas.ESTADO = 'menu'

# ================= CONTROLADOR GENERAL DE VENTANAS =================
def verVentanita():
    if ayudas.ESTADO == 'menu':
        pantalla_menu()
    elif ayudas.ESTADO == 'historial':
        pantalla_historial()
    elif ayudas.ESTADO == 'intro_nivel':
        pantalla_intro_nivel()
    elif ayudas.ESTADO == 'jugando':
        pantalla_jugando()
    elif ayudas.ESTADO == 'ganaste':
        pantalla_fin(True)
    elif ayudas.ESTADO == 'perdiste':
        pantalla_fin(False)