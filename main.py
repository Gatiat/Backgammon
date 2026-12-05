# main.py
# Ответственный: Гатиатуллин Эльдар (Git-редактор)
# Файл для сбоки всех веток и началом игрового цикла.
import pygame
import state
from settings import *
from game_logic import *
from ui_render import *
from ai_opponent import choose_ai_move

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
                    ai_due = None
                elif event.key in AI_KEYS:
                    state.ai_level = AI_KEYS[event.key] 
                    new_game()
                    ai_due = None
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state.ai_level == 0 or state.turn == 1:
                    handle_click(event.pos)
        if running:
            if (state.ai_level != 0 and state.turn == 2 and not state.game_over and state.legal):
                now = pygame.time.get_ticks()
                if ai_due is None:
                    ai_due = now + AI_DELAY_MS
                elif now >= ai_due:
                    choice = choose_ai_move()  
                    if choice is not None:
                        move, die = choice
                        do_move(move, die)
                    ai_due = None
            else:
                ai_due = None
            draw(screen, font_big, font_med, font_small)
            pygame.display.flip()
            clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
