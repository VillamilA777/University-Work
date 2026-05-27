import pygame
import os

tablero_inicial = [
    ["T", "C", "A", "Q", "K", "A", "C", "T"],
    ["P", "P", "P", "P", "P", "P", "P", "P"],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    ["pe", "pe", "pe", "pe", "pe", "pe", "pe", "pe"],
    ["to", "ca", "al", "qu", "ki", "al", "ca", "to"],
]

imagenes_piezas = {}

def cargar_imagenes(tamaño_celda):
    piezas = ["K", "Q", "T", "A", "C", "P", "to", "pe", "ca", "al", "ki", "qu"]
    
    for pieza in piezas:
        ruta = os.path.join("imagenes", f"{pieza}.png")
        imagen = pygame.image.load(ruta)
        imagen = pygame.transform.scale(imagen, (tamaño_celda, tamaño_celda))
        imagenes_piezas[pieza] = imagen


def dibujar_piezas(pantalla, tablero, tamaño_celda):
    for fila in range(8):
        for col in range(8):
            pieza = tablero[fila][col]
            if pieza != " ":
                x = col * tamaño_celda
                y = fila * tamaño_celda
                pantalla.blit(imagenes_piezas[pieza], (x, y))