import pygame
from Constantes import *
from Preguntas import *
from Funciones import *

pygame.init()

def mostrar_juego(pantalla:pygame.Surface,cola_eventos:list[pygame.event.Event],datos_juego:dict) -> str:
    ventana = "jugar"
    
    cuadro_pregunta = crear_elemento_juego("MENU PYGAME 115\Texturas\Textura_pregunta.jpg",ANCHO_PREGUNTA,ALTO_PREGUNTA,80,100)
    lista_respuestas = crear_lista_respuestas("MENU PYGAME 115\Texturas\Textura_respuesta.jpg",125,260,3)
    pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
    
    for evento in cola_eventos:
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                responder_pregunta_pygame(lista_respuestas,evento.pos,SONIDO_CLICK,datos_juego,lista_preguntas,pregunta_actual)
                pregunta_actual = obtener_pregunta_actual(datos_juego,lista_preguntas)
                cuadro_pregunta = crear_elemento_juego("MENU PYGAME 115\Texturas\Textura_pregunta.jpg",ANCHO_PREGUNTA,ALTO_PREGUNTA,80,100)
                lista_respuestas = crear_lista_respuestas("MENU PYGAME 115\Texturas\Textura_respuesta.jpg",125,260,3)
    
    if datos_juego.get("cantidad_vidas") == 0:
        ventana = "terminado"
    
    pantalla.fill(COLOR_BLANCO)
    mostrar_datos_juego_pygame(pantalla,datos_juego)
    mostrar_pregunta_pygame(pregunta_actual,pantalla,cuadro_pregunta,lista_respuestas)
    
    return ventana    