# main.py
# Ответственный: Гатиатуллин Эльдар (Git-редактор)
# Файл для сбоки всех веток и началом игрового цикла.
import pygame
from settings import *
from game_logic import *
from ui_render import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Длинные нарды")
    clock = pygame.time.Clock()
    font_big = pygame.font.SysFont("arial,dejavusans", 40, bold=True)
    font_med = pygame.font.SysFont("arial,dejavusans", 22, bold=True)
    font_small = pygame.font.SysFont("arial,dejavusans", 16)
    new_game()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    new_game()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                handle_click(event.pos)
        if running:
            draw(screen, font_big, font_med, font_small)
            pygame.display.flip()
            clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
