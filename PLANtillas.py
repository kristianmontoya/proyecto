"""
    elif ayudas.ACCION == 'saltando_derecha':
        saltar(jugador)
        cargarAnimaciones(jugador,4)
        jugador.coord.x += 20 
        ayudas.ACCION = 'ninguna'

    elif ayudas.ACCION == 'saltando_izquierda':
            saltar(jugador)
            cargarAnimaciones(jugador,5)
            jugador.coord.x -= 20 
            ayudas.ACCION = 'ninguna'



  jugador.gravedad.x -= jugador.velocidad.x * FRICCION
    jugador.velocidad +=  jugador.gravedad
    jugador.coord += jugador.velocidad + 0.5 * jugador.gravedad

    if jugador.coord.x > ANCHO:
        jugador.coord.x = 0
    if jugador.coord.x < 0:
        jugador.coord.x = ANCHO

    jugador.sprite.rect.midbottom = jugador.coord

    print("El valor de jugador.coord es:", jugador.coord)

    jugador.sprite.rect.midbottom = jugador.coord


"""
