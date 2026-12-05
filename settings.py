# settings.py
# Ответсвенный: Клещевич Лев (Разработчик)
# Описание констант размеров и цветов для объектов игры.
import pygame

WHITE, BLACK = 1, 2
OFF = "off"
NAMES = {WHITE: "Белые", BLACK: "Чёрные"}
CHIP_COLORS = {WHITE: (245, 245, 240), BLACK: (35, 35, 40)}

WIDTH, HEIGHT = 1340, 760
BOARD_X, BOARD_Y = 170, 100
BOARD_W, BOARD_H = 1000, 600
BAR_W = 40
POINT_W = (BOARD_W - BAR_W) // 12
MID_Y = BOARD_Y + BOARD_H // 2
CHIP_R = 24
MAX_VISIBLE = 6
TOTAL = 15
TRAY_W = 125
TRAY_H = BOARD_H // 2 - 6
TRAY_GAP = 25

COLOR_BG = (25, 60, 40)
COLOR_FRAME = (85, 55, 30)
COLOR_BOARD = (205, 170, 115)
COLOR_LIGHT_TRI = (229, 207, 169)
COLOR_DARK_TRI = (153, 88, 65)
COLOR_SELECTED = (255, 220, 60)
COLOR_MOVE = (80, 220, 100)
COLOR_CLOSED = (180, 65, 55)
COLOR_TEXT = (240, 240, 240)
COLOR_TEXT_GRAY = (185, 185, 185)

AI_LEVEL_NAMES = {
    0: "Вдвоём",
    1: "Лёгкий",
    2: "Средний",
    3: "Сложный",
}
AI_KEYS = {
    pygame.K_0: 0,
    pygame.K_1: 1,
    pygame.K_2: 2,
    pygame.K_3: 3,
}
AI_DELAY_MS = 700
