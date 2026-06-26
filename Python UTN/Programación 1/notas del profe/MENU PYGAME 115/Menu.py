import pygame
from Constantes import *
from Funciones import *

pygame.init()
fondo_menu = pygame.transform.scale(pygame.image.load("MENU PYGAME 115\Texturas\Fondo.jpg"),PANTALLA)
lista_botones = crear_lista_botones("MENU PYGAME 115\Texturas\Textura_respuesta.jpg",150,125,4)
lista_texto_botones = ["JUGAR","AJUSTES","RANKINGS","SALIR"]
lista_pos_botones = [(90,10),(50,10),(150,10),(40,10)]

def mostrar_menu(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event]) -> str:
    #La función se encarga de mostrar visualmente como se va a ver la ventana del menú, tambien se encarga de su comportamiento por cada fotograma
    #La función va a devolver la ventana en la que estoy situado
    ventana = "menu"
    
    #a.Gestionamos los eventos
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i in range(len(lista_botones)):
                if lista_botones[i]["rectangulo"].collidepoint(evento.pos):
                    SONIDO_CLICK.play()
                    ventana = lista_texto_botones[i].lower()
        if evento.type == pygame.MOUSEMOTION:
            for i in range(len(lista_botones)):
                if lista_botones[i]["rectangulo"].collidepoint(evento.pos):
                    # print(f"ESTAS SOBRE EL BOTON: {lista_texto_botones[i]}")
                    lista_botones[i]["superficie"] = pygame.image.load("MENU PYGAME 115\Texturas\Fondo.jpg")
                    lista_botones[i]["superficie"] = pygame.transform.scale(lista_botones[i]["superficie"],(ANCHO_BOTON,ALTO_BOTON))
                else:
                    lista_botones[i]["superficie"] = pygame.image.load("MENU PYGAME 115\Texturas\Textura_respuesta.jpg")
                    lista_botones[i]["superficie"] = pygame.transform.scale(lista_botones[i]["superficie"],(ANCHO_BOTON,ALTO_BOTON))
                    
        
        #b.Actualizamos cambios
    
    #b.Actualizamos cambios
    
    #c.Dibujar los cambios en pantalla
    pantalla.blit(fondo_menu,(0,0))
    for i in range(len(lista_botones)):
        mostrar_texto(lista_botones[i]["superficie"],lista_texto_botones[i],(90,10),FUENTE_ARIAL_30_NEGRITA,COLOR_BLANCO)
        pantalla.blit(lista_botones[i]["superficie"],lista_botones[i]["rectangulo"])
        
    
    
    return ventana
