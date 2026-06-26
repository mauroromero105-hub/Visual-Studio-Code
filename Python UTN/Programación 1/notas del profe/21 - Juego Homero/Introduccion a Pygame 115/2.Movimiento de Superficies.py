import pygame
from Constantes import *
import random
from Funciones import *

pygame.init() #Reservar en memoria todos los recursos necesarios para que funcione pygame

pygame.display.set_caption("MI PRIMER JUEGO 115")
icono = pygame.image.load("icono.png")
pygame.display.set_icon(icono)

pantalla = pygame.display.set_mode((800,600))
ejecutando = True
reloj = pygame.time.Clock()
fuente_sistema = pygame.font.SysFont("Arial",25,True)
sentido = "derecha"

evento_aleatorio = pygame.USEREVENT
pygame.time.set_timer(evento_aleatorio,random.randint(1111,11111),random.randint(1,5))

#Elemento Juego
#Cada elemento del juego va a tener dos cosas puntuales
#Una superficie --> La textura del elemento
#Un rectangulo --> Es un objeto especial que me permite tener la coordenadas del personaje y tambien definir el comportamiento del mismo dentro del juego

#HOMERO

homero = {}
homero["superficie"] = pygame.image.load("homero.png")
homero["superficie"] = pygame.transform.scale(homero["superficie"],TAMAÑO_HOMERO)
homero["superficie_derecha"] = pygame.transform.flip(homero["superficie"],True,False)
homero["rectangulo"] = pygame.rect.Rect(50,370,ANCHO_HOMERO,ALTO_HOMERO)

#PARED

pared = crear_elemento_juego("pared.jpeg",100,200,300,350)

#ENEMIGO

samara = crear_elemento_juego("SAMARA.png",ANCHO_HOMERO,ALTO_HOMERO,400,370)

debug = False
estado_juego = True

#PANTALLA GAME OVER
exorcista = pygame.image.load("EXORCISTA.gif")
exorcista = pygame.transform.scale(exorcista,(800,600))

aparecio_enemigo = False

while ejecutando: 
    reloj.tick(FPS)
    
    #a.Gestionar Eventos
    for evento in pygame.event.get():
        #b.Actualizar Juego
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if pared["rectangulo"].collidepoint(evento.pos):
                print("LE HICISTE CLICK A LA PARED")
                aparecio_enemigo = True
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_TAB:
                debug = not debug
        elif evento.type == evento_aleatorio:
            #33% de probabilidad
            numero_random = random.randint(1,3)
            
            print("HOLA")
            if numero_random == 1:        
                aparecio_enemigo = True
    
    #b.Actualizar Juego 
    lista_teclas = pygame.key.get_pressed() 
    
    if lista_teclas[pygame.K_LEFT]:
        sentido = "izquierda"
        homero["rectangulo"].x -= 1
        if lista_teclas[pygame.K_LSHIFT]:
            homero["rectangulo"].x -= 2
    if lista_teclas[pygame.K_RIGHT]:
        sentido = "derecha"
        homero["rectangulo"].x += 1
        if lista_teclas[pygame.K_LSHIFT]:
            homero["rectangulo"].x += 2
    #Limites de homero
    
    if homero["rectangulo"].x < 0:
        homero["rectangulo"].x += 3
    elif homero["rectangulo"].x > 680:
        homero["rectangulo"].x -= 3
        
    if aparecio_enemigo == True and samara["rectangulo"].x > homero["rectangulo"].x:
        samara["rectangulo"].x -= 1
    elif aparecio_enemigo == True and samara["rectangulo"].x < homero["rectangulo"].x:
        samara["rectangulo"].x += 1
        
    if homero["rectangulo"].colliderect(pared["rectangulo"]):
        if sentido == "izquierda":
            homero["rectangulo"].x += 3    
        elif sentido == "derecha":
            homero["rectangulo"].x -= 3
    
    if aparecio_enemigo == True and homero["rectangulo"].colliderect(samara["rectangulo"]):
        estado_juego = False

    
    if estado_juego == True:
        #c.Dibujar en Pantalla
        pantalla.fill(COLOR_BLANCO)
        pygame.draw.rect(pantalla,COLOR_AZUL,(0,550,800,75))
        
        pantalla.blit(pared["superficie"],pared["rectangulo"])
        
        #ENEMIGO
        if aparecio_enemigo == True:
            pantalla.blit(samara["superficie"],samara["rectangulo"])
        
        #EL PERSONAJE LO MUESTRO SIEMPRE AL FINAL
        
        if sentido == "izquierda": 
            pantalla.blit(homero["superficie"],homero["rectangulo"])
        elif sentido == "derecha":
            pantalla.blit(homero["superficie_derecha"],homero["rectangulo"])
        
        if debug == True:
            pygame.draw.rect(pantalla,COLOR_ROJO,homero["rectangulo"],2)
            pygame.draw.rect(pantalla,"#056010",pared["rectangulo"],2)

            texto_fps = fuente_sistema.render(f"FPS: {round(reloj.get_fps(),2)}",True,COLOR_NEGRO)
            pantalla.blit(texto_fps,(10,10))
    else:
        pantalla.blit(exorcista,(0,0))
        #GRITO
    
    #d.Actualizar Fotograma
    pygame.display.flip()
    
pygame.quit()