from Ayudas import*
from ParsonsPr import*
from enemigo import *
from boton import *
from moneda import *
from imagenes import *
from nube import *
from progreso import *



tierra1 = "./mapas/ciudad1/ciudad1.tmx"

def cargartierra1(mapa):
    datos_mapa = load_pygame(mapa)
    
    # Cache para tiles escalados (evita recalcular el mismo tile)
    tile_cache = {}
    
    for capa in datos_mapa.visible_layers:
        if hasattr(capa, 'data'):
            for x, y, surf in capa.tiles():
                if surf is None:
                    continue
                
                # Obtener el ID único del tile (o usar la imagen misma como clave)
                tile_key = (surf.get_width(), surf.get_height(), id(surf))
                
                # Escalar solo si no está en caché
                if tile_key not in tile_cache:
                    tile_cache[tile_key] = pygame.transform.scale(surf, (TILESIZE+1, TILESIZE+1))
                
                # Usar la imagen escalada de la caché
                resized_image = tile_cache[tile_key]
                
                # Crear sprite (reconsiderar si necesitas un Sprite para cada tile)
                sprite = pygame.sprite.Sprite()
                sprite.image = resized_image
                sprite.rect = sprite.image.get_rect()
                sprite.rect.x = x * TILESIZE+1
                sprite.rect.y = y * TILESIZE+1

                if capa.name == "borde" or capa.name == "edificios" or capa.name == "arboles" or capa.name == "objetos":
                    COLISIONES.add(sprite)

                if capa.name == "suelo" or capa.name == "carretera" or capa.name == "acera":
                    FONDO.add(sprite)

                CAMARA.add(sprite)

class Lupin:
    sprite = None
    archivo = 'Lupin'
    imagen = "./imagenes/lupin/esperando/1.png"
    size = VECTOR((35,53))
    coord = VECTOR((250,700))
    velocidad = 32
    indice = 0
    movimientos = []
    vida = 100

jugador2(Lupin)


class enemigo:
    sprite = None
    archivo = 'humo'
    imagen = './imagenes/humo/esperando/1.png'
    size = VECTOR((35,44))
    coord = VECTOR((290,760))
    indice = 0
    movimientos = []
    velocidad = VECTOR((64,0))
    distanciaAtaque = 80
    distanciaDetecta = 360
    ataque_cooldown = 0  # Tiempo de espera tras atacar
    atacando = False
    retirada = 0  # Tiempo de retirada en frames
    animacion_ataque_activa = False
    tiempo_animacion_ataque = 0
    duracion_animacion_ataque = 6 # 6 imagenes para atacar

crearEnemigo(enemigo)

class botonReintentar:
    boton = None
    click = False
    texto = "Volver"
    font = arialblack
    fontSize = 20
    colorInactivo = darkorange2
    colorActivo = tan1
    colorTexto = negro
    coord = VECTOR(100, 300)
    size = VECTOR(120, 30)
    borde = False
    tipo = 'system' # 'ttf'





class gameovertext:
    texto = "¡La ciudad esta Contaminada!"
    font = arial
    size = 30
    color = red
    coord = VECTOR(100, 200)
    parpadeando = True
    parpadear = pygame.USEREVENT + 1
    pygame.time.set_timer(parpadear, 800)  # Configura el temporizador para parpadear cada 800 ms

class barramoneda:
    coord = VECTOR(150,10)
    size = VECTOR(300,30)
    salud = 0
    max = 100
    colorFondo = negro
    colorFrente = yellow1


class barranube:
    coord = VECTOR(250,10)
    size = VECTOR(300,30)
    salud = 0
    max = 100
    colorFondo = negro
    colorFrente = azul

class imagennube :
    size = VECTOR(37,40)
    coord = VECTOR(200,10)
    archivo = pygame.image.load(nubecitaimagen).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))

class imagenmoneda:
    size = VECTOR(37,40)
    coord = VECTOR(100,10)
    archivo = pygame.image.load(moneditaimagen).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))

#class progreso1:
#    size = VECTOR(600,40)
 #   coord = VECTOR(MEDIO_ANCHO-350,ALTO-10)
  #  color = negro
   # progress = 0
    #progress_increment = 1
    #completed = False

#class Temporizador1:
    #inicio = pygame.time.get_ticks()
    #duracion = 60

class ganarvertexto:
    texto = "¡Lograste Salvar La Ciudad!"
    font = arial
    size = 30
    color = springgreen3
    coord = VECTOR(100, 200)
    parpadeando = True
    parpadear = pygame.USEREVENT + 1
    pygame.time.set_timer(parpadear, 800)  # Configura el temporizador para parpadear cada 800 ms

class botonvolver:
    boton = None
    click = False
    texto = 'Jugar de nuevo'
    font = arialblack
    fontSize = 20
    colorInactivo = darkorange2
    colorActivo = tan1
    colorTexto = negro
    coord = VECTOR(100,300)
    size = VECTOR(170,30)
    borde = False
    tipo = 'system' # 'ttf'

class botonsalir:
    boton = None
    click = False
    texto = 'Salir'
    font = arialblack
    fontSize = 20
    colorInactivo = darkorange2
    colorActivo = tan1
    colorTexto = negro
    coord = VECTOR(100,340)
    size = VECTOR(170,30)
    borde = False
    tipo = 'system' # 'ttf'

class Temporizador1:
    inicio = pygame.time.get_ticks()
    duracion = 90  # segundos


def ventana3():

    emptySprites()
    cargartierra1(tierra1)
        
    CAMARA.add(Lupin.sprite)
    #CAMARA.add(enemigo.sprite)
    #progreso(progreso1)
    Saxo.stop()

    #for m in moneditas:
        #cargarAnimacionMoneda(moneda,0,m)
        #CAMARA.add(m)

    for n in nubecitas:
        cargarAnimacioNube(nube,0,n)
        CAMARA.add(n)

    camara(Lupin)
    mover2(Lupin)
    enemigoAtaca(enemigo,Lupin)

    
    # Calcular tiempo restante
    tiempo_actual = (pygame.time.get_ticks() - Temporizador1.inicio) // 1000
    #tiempo_restante = Temporizador1.duracion - tiempo_actual
    tiempo_restante = max(0, Temporizador1.duracion - tiempo_actual)

    # Mostrar tiempo en pantalla
    fuente = pygame.font.SysFont(None, 40)
    texto = fuente.render(f"Tiempo: {tiempo_restante}", True, (255,255,255))
    ventana.blit(texto, (600, 10))


    if tiempo_restante <= 0:
        tiempo_restante = 0

        intermitenteTextoSistema(gameovertext)
        boton(botonReintentar)
        boton(botonsalir)


        if click(botonReintentar):
            Temporizador1.inicio = pygame.time.get_ticks()  # reinicia tiempo
            jugador2(Lupin)
            botonReintentar.click = False

        if click(botonsalir):
            victoria.stop()  # Detiene la música de victoria
            pygame.quit()
            sys.exit()
            botonsalir.click = False
            
    
    #nube.vida = leer_vida
    #if nube.vida > 0:
        #font = pygame.font.SysFont(None, 24)
        #text = font.render(f'Vida: {nube.vida}', True, (255, 255, 255))
        #ventana.blit(text, (10, 10))

    #else:
        #intermitenteTextoSistema(gameovertext)
        #silenciar musica y cambiarla por otra
        #tranqui.stop()
        #muerte.play(-1)
        #imagenDead = pygame.image.load('./imagenes/SPRITE1/muerto/1.png').convert_alpha()
        #Lupin.sprite.image = pygame.transform.scale(imagenDead, (44,50))
        #boton(botonReintentar)

        #if click(botonReintentar):
            #muerte.stop()  # Detiene la música de muerte
            #tranqui.play(-1)  # Reproduce la música de fondo nuevamente
            #guardar_vida(100)  # Reinicia la vida del jugador a 100 en el archivo
            #Ayudas.actual = 'ventana3'
            #jugador2(Lupin)  # Reinicia el juego volviendo a la ventana3
            #botonReintentar.click = False  # Reinicia el estado del botón

    for m in nubecitas:
        if m.rect.colliderect(Lupin.sprite.rect.x,
                             Lupin.sprite.rect.y,
                             Lupin.size.x,Lupin.size.y):
            
            cloude.play()
            nubecitas.remove(m)  # Elimina la moneda al ser recogida
            if barranube.salud < 100:
                barranube.salud = agarrar_nube(5)  # Incrementa la salud de la barra al recoger una moneda


    imagen(imagennube)

    barranube.salud = leer_nube()
    barradesalud(barranube)

    if barranube.salud >= 100:
        intermitenteTextoSistema(ganarvertexto)
        #tranqui.stop()  # Detiene la música de fondo
        victoria.play()  # Reproduce la música de victoria
        boton(botonvolver)
        boton(botonsalir)

        if click(botonvolver):
            barranube.salud = guardar_nube(0)  # Reinicia la salud de la barra
            victoria.stop()  # Detiene la música de victoria
            #tranqui.play(-1)  # Reproduce la música de fondo nuevamente
            jugador2(Lupin)
            botonvolver.click = False
        


        if click(botonsalir):
            victoria.stop()  # Detiene la música de victoria
            pygame.quit()
            sys.exit()
            botonsalir.click = False

    






    #Lupin.vida = leer_vida()  # Lee la vida actual del jugador desde el archivo
    #if Lupin.vida > 0:
        #font = pygame.font.SysFont(None, 24)
        #text = font.render(f'Vida: {Lupin.vida}', True, (255, 255, 255))
        #ventana.blit(text, (10, 10))

    #else:
        #intermitenteTextoSistema(gameovertext)
        #silenciar musica y cambiarla por otra
        #tranqui.stop()
        #muerte.play(-1)
        #imagenDead = pygame.image.load('./imagenes/SPRITE1/muerto/1.png').convert_alpha()
        #Lupin.sprite.image = pygame.transform.scale(imagenDead, (44,50))
        #boton(botonReintentar)

        #if click(botonReintentar):
            #muerte.stop()  # Detiene la música de muerte
            #tranqui.play(-1)  # Reproduce la música de fondo nuevamente
            #guardar_vida(100)  # Reinicia la vida del jugador a 100 en el archivo
            #Ayudas.actual = 'ventana3'
            #jugador2(Lupin)  # Reinicia el juego volviendo a la ventana3
            #botonReintentar.click = False  # Reinicia el estado del botón

    #for m in moneditas:
        #if m.rect.colliderect(Lupin.sprite.rect.x,
                             #Lupin.sprite.rect.y,
                             #Lupin.size.x,Lupin.size.y):
            
            #mario_coin.play()
            #moneditas.remove(m)  # Elimina la moneda al ser recogida
            #if barramoneda.salud < 100:
                #barramoneda.salud = agarrar_moneda(10)  # Incrementa la salud de la barra al recoger una moneda

    #imagen(imagenmoneda)

    #barramoneda.salud = leer_monedas()
    #barradesalud(barramoneda)

    #if barramoneda.salud >= 100:
        #intermitenteTextoSistema(ganarvertexto)
        #tranqui.stop()  # Detiene la música de fondo
        #victory.play()  # Reproduce la música de victoria
        #boton(botonvolver)
        #boton(botonsalir)

        #if click(botonvolver):
            #barramoneda.salud = guardar_monedas(0)  # Reinicia la salud de la barra
            #victory.stop()  # Detiene la música de victoria
            #tranqui.play(-1)  # Reproduce la música de fondo nuevamente
            #jugador2(Lupin)
            #botonvolver.click = False
        


        #if click(botonsalir):
            #victory.stop()  # Detiene la música de victoria
            #pygame.quit()
            #sys.exit()
            #botonsalir.click = False


    
    
