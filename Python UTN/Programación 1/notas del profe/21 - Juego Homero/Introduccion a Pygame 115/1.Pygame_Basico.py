#Introducción
#Pygame es un contenedor de Python para la biblioteca SDL, que significa Simple DirectMedia Layer.
#SDL brinda acceso multiplataforma a los componentes de hardware multimedia subyacentes de su sistema, como sonido, video, mouse, teclado y joystick. 

#Esta librería te permite:
#Levantar imágenes en formato PNG, BMP,  JPG, entre otros.
#Usar sistemas de sonido con audio en formato WAV, OGG, MP3.
#Realizar operaciones relacionadas con el gestor de ventanas.
#Manejar eventos de la aplicación.
#Manejo de dispositivos de entrada tales como mouse y teclado.
#Crear temporizadores para realizar acciones.
#Manejar colisiones entre objetos.
#Manejar un sistema de Sprites para elementos del juego.

#Ciclo de vida -> Es como una pelicula que se reproduce constantemente en mi programa, cada fotograma es una actualizacion al estado del juego que queremos hacer
#Para generar mi ciclo de vida generar un bucle infinito while que se encarga de actualizar constantemente lo que ocurre en pantalla, para poder interactuar con eso.

#Estructura basica de pygame

#1.Inicializacion/Configuracion de pygame

import pygame
from Constantes import *
import random

pygame.init() #Reservar en memoria todos los recursos necesarios para que funcione pygame

#Configuraciones basicas de mi juego
pygame.display.set_caption("MI PRIMER JUEGO 115")
icono = pygame.image.load("icono.png")
pygame.display.set_icon(icono)

#Configurar pantalla/ventana
pantalla = pygame.display.set_mode(PANTALLA)
ejecutando = True

#Creamos un reloj
reloj = pygame.time.Clock()
contador = 0

color_random = COLOR_ROJO

#EVENTOS PROPIOS
evento_1_segundo = pygame.USEREVENT #32866
pygame.time.set_timer(evento_1_segundo,1000)

evento_3_segundos = pygame.USEREVENT + 1  #32867
pygame.time.set_timer(evento_3_segundos,3000)

# evento_10_segundos = pygame.USEREVENT + 2  #32868
# pygame.time.set_timer(evento_3_segundos,10000)

tiempo_juego = 30

#TEXTO

fuente_sistema = pygame.font.SysFont("Arial",25,True)
fuente_descargada = pygame.font.Font("Brunson.ttf",25)

#FONDO PANTALLA

fondo_pantalla = pygame.image.load("fondo.png")
fondo_pantalla = pygame.transform.scale(fondo_pantalla,PANTALLA)

#POS CIRCULO
x = 250
y = 250

#POS MOUSE
pos_mouse = (250,250)

#SONIDO
sonido_click = pygame.mixer.Sound("click.mp3")
#sonido_click.set_volume(0.5)

#MUSICA
pygame.mixer.init()#Inicializar el mixer
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.set_volume(0)
# pygame.mixer.music.play()#SE EJECUTA LA MUSICA UNA SOLA VEZ
pygame.mixer.music.play(-1)#SE EJECUTA LA MUSICA SIEMPRE

#2.Creamos el bucle infinito que maneja nuestro juego
while ejecutando:
    reloj.tick(FPS)
    contador += 1
    
    #print(f"FPS: {round(reloj.get_fps())}")
    #a.Manejar Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            #b.Actualizar Juego
            ejecutando = False
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                print("TOQUE CLICK IZQUIERDO")
                x = evento.pos[0]
                y = evento.pos[1]
                sonido_click.play()
            elif evento.button == 3:
                print("TOQUE CLICK DERECHO")
        elif evento.type == pygame.MOUSEBUTTONUP:
            print("SOLTE EL CLICK")
        elif evento.type == pygame.MOUSEMOTION:
            pos_mouse = evento.pos
            # x = evento.pos[0] #Pos x del click
            # y = evento.pos[1] #Pos y del click
        elif evento.type == evento_1_segundo:
            tiempo_juego -= 1
        elif evento.type == evento_3_segundos:
            color_random = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
            
            # x = random.randint(50,450)
            # y = random.randint(75,425)
        # elif evento.type == pygame.KEYDOWN:
        #     if evento.key == pygame.K_SPACE:
        #         y -= 3
        
        #Este evento me va a funcionar, pero esta centrado más para ingresar texto
        # elif evento.type == pygame.TEXTINPUT:
        #     if evento.text == " ":
        #         y -= 3
    
    #b.Actualizar Juego
    
    #Manejo de teclas
    
    teclado = pygame.key.get_pressed()
    
    if teclado[pygame.K_SPACE] == True:
        y -= 2
        
    if teclado[pygame.K_RIGHT]:
        x += 1
    elif teclado[pygame.K_LEFT]:
        x -= 1
        
    #Gravedad simple
    if y <= 250:
        y += 1
    
    # if contador == 15:
    #     color_random = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
    #     contador = 0
        
    if tiempo_juego == 0:
        print("GAME OVER")
        ejecutando = False
    
    # print(f"POS MOUSE {pos_mouse}")
    # print(f"POS CIRCULO (x = {x}) (y = {y})")
    
    # if pos_mouse[0] > x:
    #     x += 1
    # elif pos_mouse[0] < x:
    #     x -= 1
        
    # if pos_mouse[1] > y:
    #     y += 1
    # elif pos_mouse[1] < y:
    #     y -= 1
        
    texto_tiempo = fuente_sistema.render(f"TIEMPO RESTANTE: {tiempo_juego} segundos",True,COLOR_NEGRO) 
    #texto_tiempo = fuente_descargada.render("HOLA MUNDO",True,COLOR_NEGRO) 
    
    #c.Dibujar los cambios
    
    #DIBUJAMOS UN COLOR
    #pantalla.fill((255,255,255))
    #pantalla.fill(color_random)
    pantalla.fill(COLOR_BLANCO)
    #pantalla.fill("white")
    #pantalla.fill("#FF0000")
    
    #DIBUJAMOS UN FONDO
    
    #pantalla.blit(fondo_pantalla,(0,0))
    
    #print(tiempo_juego)
    pantalla.blit(texto_tiempo,(10,10))
    pygame.draw.circle(pantalla,color_random,(x,y),30)
    
    
    #d.Actualizamos el fotograma
    pygame.display.flip()#Actualiza todo el fotograma
    #pygame.display.update((200,200,100,100))#Actualiza parte del fotograma
    
    
#3.Cerrar el juego
pygame.quit()