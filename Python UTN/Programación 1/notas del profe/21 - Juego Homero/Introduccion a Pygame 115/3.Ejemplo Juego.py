import pygame
from Constantes import *
from Preguntas import *
from Funciones import *

pygame.init()

pygame.display.set_caption("PREGUNTADOS")
#Icono --> El que quieran

pantalla = pygame.display.set_mode(PANTALLA)
ejecutando = True

datos_juego = crear_datos_juego()
reloj = pygame.time.Clock()

evento_3_s = pygame.USEREVENT
pygame.time.set_timer(evento_3_s,3000)
sonido_click = pygame.mixer.Sound("click.mp3")

pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)

#CUADRO PREGUNTA
cuadro_pregunta = crear_elemento_juego("textura_pregunta.jpg",ANCHO_PREGUNTA,ALTO_PREGUNTA,80,100)

#RESPUESTAS

lista_respuestas = crear_lista_respuestas("textura_respuesta.jpg",125,260,3)

while ejecutando:
    reloj.tick(FPS)
    #a.Capturar los eventos
    for evento in pygame.event.get():
        #b.Actualizar juego
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                responder_pregunta_pygame(lista_respuestas,evento.pos,sonido_click,datos_juego,lista_preguntas,pregunta_actual)
                pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
                cuadro_pregunta = crear_elemento_juego("textura_pregunta.jpg",ANCHO_PREGUNTA,ALTO_PREGUNTA,80,100)
                lista_respuestas = crear_lista_respuestas("textura_respuesta.jpg",125,260,3)

    #b.Actualizar juego
    
    if datos_juego.get("cantidad_vidas") == 0:
        ejecutando = False
    
    #c.Dibujar la pantalla
    pantalla.fill(COLOR_BLANCO)
    mostrar_datos_juego_pygame(pantalla,datos_juego)
    #Dibujo pregunta
    mostrar_texto(cuadro_pregunta["superficie"],pregunta_actual.get("descripcion"),(10,10),FUENTE_ARIAL_30)
    pantalla.blit(cuadro_pregunta["superficie"],cuadro_pregunta["rectangulo"])
    
    #Dibujo respuesta
    
    mostrar_texto(lista_respuestas[0]["superficie"],pregunta_actual.get("respuesta_1"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
    mostrar_texto(lista_respuestas[1]["superficie"],pregunta_actual.get("respuesta_2"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
    mostrar_texto(lista_respuestas[2]["superficie"],pregunta_actual.get("respuesta_3"),(20,20),FUENTE_ARIAL_20,COLOR_BLANCO)
    
    for i in range(len(lista_respuestas)):
        pantalla.blit(lista_respuestas[i]["superficie"],lista_respuestas[i]["rectangulo"])
        
    
    
    #d.Actualizar fotograma
    pygame.display.flip()
    
pygame.quit()
    