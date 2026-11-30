from Ayudas import *
from Imagenes import * 
from boton import *
from emergente import *




#zona de variables




class fondoPrincipal:
    size = VECTOR(ANCHO,ALTO)
    coord = VECTOR(0,0)
    archivo = pygame.image.load(Bici).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0

class titulo:
   texto = "CUIDA TU CIUDAD"
   size = 75
   color = NEGRO
   font = letra5
   coord = VECTOR(350,200)


class botonJugar:
    boton = None
    click = False
    texto = 'JUGAR'
    font = letra7
    fontSize = 20
    colorInactivo = Celeste
    colorActivo = darkgoldenrod4
    colorTexto = negro
    coord = VECTOR(610,540)
    size = VECTOR(100,50)
    borde = False
    tipo = 'system'

class botonHistoria:
    boton = None
    click = False
    texto = 'HISTORIA'
    font = letra7
    fontSize = 20
    colorInactivo = Celeste
    colorActivo = darkgoldenrod4
    colorTexto = negro
    coord = VECTOR(610,600)
    size = VECTOR(100,50)
    borde = False
    tipo = 'system'

    


class logo: 
    size = VECTOR(200,200)
    coord = VECTOR(MEDIO_ANCHO-80,MEDIO_ALTO-25)
    archivo = pygame.image.load(safari).convert_alpha()
    imagen = pygame.transform.scale(archivo,(size.x,size.y))
    posicion = 0



    #zona de funciones



def ventana2():

    desplazarFondo(fondoPrincipal)
    imagen(logo)
    
    mostrarTextoSistema(titulo)
    boton(botonJugar)
    boton(botonHistoria)

    if click(botonJugar):
        Ayudas.actual = "ventana3"
        botonJugar.click = False

    if click (botonHistoria):
        Ventanaemergente.titulo = "SMOKE CITY"
        Ventanaemergente.mensaje = "¡SALVA ESTA CIUDAD LLENA DE CAOS!"
        Ventanaemergente.show = True

        emergente(Ventanaemergente,botonHistoria)