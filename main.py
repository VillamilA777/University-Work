
# python -m venv mi_entorno
# .\mi_entorno\Scripts\Activate.ps1
# pip install pygame
# python .\trabajo.py

import pygame,sys
from pygame.locals import *

def main():
    pygame.init()
    ANCHO = 400
    ALTO = 300
    screen = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Mi primer juego")
    clock = pygame.time.Clock()
    #TODO
    BLANCO = (255, 255, 255)
    NEGRO = (0, 0, 0)
    
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            
            screen.fill(BLANCO)
            font = pygame.font.SysFont("Arial", 30)
            text = font.render("Hola Mundo!", True, NEGRO)

            text_rect = text.get_rect()
            text_rect.center =  (ANCHO // 2, ALTO // 2)

            screen.blit(text, text_rect)
            pygame.display.flip()
            clock.tick(60)
    
if __name__ == "__main__":
    main()
