import pygame
from Funciones import *
from Constantes import *
from Preguntas import lista_preguntas

#Ventanas/Seccion del juego que vayamos a usar
from Menu import *
from Juego import *
from Ajustes import *
from Terminado import *
from Rankings import *

pygame.init()

pygame.display.set_caption("PREGUNTADOS")
pantalla = pygame.display.set_mode(PANTALLA)

#Icono --> El que quieran
pygame.display.set_icon(pygame.image.load("MENU PYGAME 115\Texturas\Icono.png"))
reloj = pygame.time.Clock()

datos_juego = crear_datos_juego()
ventana_actual = "menu"
bandera_juego = False

lista_rankings = []

#Cargar la lista de preguntas del csv

while(True):
    reloj.tick(FPS)
    cola_eventos = pygame.event.get()#Tiene que ser una sola por cada fotograma , se crea acá
    
    #Los unicos eventos que manejamos en la administracion de ventanas, son que tengan que ver con la ventana en si (pygame.QUIT)
        
    for evento in cola_eventos:
        if evento.type == pygame.QUIT:
            ventana_actual = "salir"
    if ventana_actual == "menu":
        #DEFINIR MUSICA MENU --> Con una bandera
            # cambiar_musica_fondo("",datos_juego)
        #Pueden tener musica de fondo en el menu tambien
            ventana_actual = mostrar_menu(pantalla,cola_eventos)
    elif ventana_actual == "jugar":
        #Toda la lógica de cuando yo le doy jugar 
        if bandera_juego == False:
            random.shuffle(lista_preguntas)
            cambiar_musica_fondo("sonidos/musica.mp3",datos_juego)
            reiniciar_estadisticas(datos_juego)
            bandera_juego = True   
        ventana_actual = mostrar_juego(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "ajustes":
        ventana_actual = mostrar_ajustes(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "rankings":
        ventana_actual = mostrar_rankings(pantalla,cola_eventos,lista_rankings)
    elif ventana_actual == "terminado":
        if bandera_juego == True:
            pygame.mixer.music.stop()
            bandera_juego = False
        ventana_actual = mostrar_game_over(pantalla,cola_eventos,datos_juego)
    elif ventana_actual == "salir":
        break
    
    pygame.display.flip()
    
pygame.quit()
