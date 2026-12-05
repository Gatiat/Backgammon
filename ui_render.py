# ui_render.py
# Ответственный: Клещевич Лев (Разработчик)
# Отрисовка интерфейса игры (доска, шашки, кубики)

import pygame
from pygame import gfxdraw
import state
from settings import *
from game_logic import *


def point_col_x(col):
    return BOARD_X + col * POINT_W + (BAR_W if col >= 6 else 0)


def to_col_top(point):
    return (point - 13, True) if point >= 13 else (12 - point, False)


def stack_positions(col, top, count):
    cx = point_col_x(col) + POINT_W // 2
    inset = 10 + CHIP_R
    start_y = BOARD_Y + inset if top else BOARD_Y + BOARD_H - inset
    step = (2 * CHIP_R - 2) * (1 if top else -1)
    return [(cx, start_y + k * step) for k in range(min(count, MAX_VISIBLE))]


def hit_test(pos):
    x, y = pos
    if not (
        BOARD_X <= x < BOARD_X + BOARD_W
        and BOARD_Y <= y < BOARD_Y + BOARD_H
    ):
        return None
    rel_x = x - BOARD_X
    bar_start = 6 * POINT_W
    if bar_start <= rel_x < bar_start + BAR_W:
        return None
    if rel_x >= bar_start + BAR_W:
        rel_x -= BAR_W
    col = rel_x // POINT_W
    return 13 + col if y < MID_Y else 12 - col


def off_tray_rect(player):
    if player == WHITE:
        x = BOARD_X + BOARD_W + TRAY_GAP
        y = BOARD_Y
    else:
        x = BOARD_X - TRAY_GAP - TRAY_W
        y = BOARD_Y + BOARD_H - TRAY_H
    return pygame.Rect(x, y, TRAY_W, TRAY_H)


def handle_click(pos):
    if state.game_over:
        return
    point = hit_test(pos)
    if state.selected is not None:
        dest = OFF if off_tray_rect(state.turn).collidepoint(pos) else point
        for move, die in state.legal:
            if move == (state.selected, dest):
                do_move(move, die)
                return
    state.selected = (
        point
        if point is not None and any(move[0] == point for move, _ in state.legal)
        else None
    )


def draw_checker(surface, center, player, radius=CHIP_R):
    cx, cy = center
    fill = CHIP_COLORS[player]
    edge = (30, 30, 30) if player == WHITE else (185, 185, 185)
    inner = (225, 225, 220) if player == WHITE else (70, 70, 78)
    gfxdraw.filled_circle(surface, cx, cy, radius, fill)
    pygame.draw.circle(surface, edge, center, radius, 2)
    gfxdraw.aacircle(surface, cx, cy, radius, edge)
    pygame.draw.circle(surface, inner, center, max(3, radius // 3))


def draw_die(surface, x, y, size, value):
    rect = pygame.Rect(x, y, size, size)
    pygame.draw.rect(surface, (248, 248, 240), rect, border_radius=8)
    pygame.draw.rect(surface, (40, 40, 40), rect, 2, border_radius=8)
    pips = {
        1: [(1, 1)],
        2: [(0, 0), (2, 2)],
        3: [(0, 0), (1, 1), (2, 2)],
        4: [(0, 0), (2, 0), (0, 2), (2, 2)],
        5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)],
        6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)],
    }
    for px, py in pips[value]:
        cx = x + round(size * (0.26 + 0.24 * px))
        cy = y + round(size * (0.26 + 0.24 * py))
        pygame.draw.circle(surface, (30, 30, 30), (cx, cy), 4)


def draw_off_tray(surface, font, player, highlighted):
    rect = off_tray_rect(player)
    pygame.draw.rect(surface, (50, 35, 22), rect, border_radius=10)
    edge = COLOR_MOVE if highlighted else (90, 65, 40)
    pygame.draw.rect(surface, edge, rect, 3 if highlighted else 2, border_radius=10)
    row_offsets = (-100, -66, -32, 32, 66)
    for k in range(state.off[player]):
        row, col = divmod(k, 3)
        center = (rect.centerx + (col - 1) * 34, rect.centery + row_offsets[row])
        draw_checker(surface, center, player, radius=14)
    label = font.render(f"{NAMES[player]}: {state.off[player]}/{TOTAL}", True, COLOR_TEXT)
    surface.blit(label, label.get_rect(center=rect.center))


def draw_board(surface):
    pygame.draw.rect(
        surface, COLOR_FRAME,
        (BOARD_X - 8, BOARD_Y - 8, BOARD_W + 16, BOARD_H + 16),
        border_radius=12,
    )
    pygame.draw.rect(surface, COLOR_BOARD, (BOARD_X, BOARD_Y, BOARD_W, BOARD_H), border_radius=6)
    for col in range(12):
        left = point_col_x(col) + 2
        right = point_col_x(col) + POINT_W - 2
        center = (left + right) // 2
        bottom = BOARD_Y + BOARD_H - 1
        top_pts = [(left, BOARD_Y), (right, BOARD_Y), (center, MID_Y - 18)]
        bot_pts = [(left, bottom), (right, bottom), (center, MID_Y + 18)]
        colors = (COLOR_LIGHT_TRI, COLOR_DARK_TRI)
        for point, pts, color in (
            (13 + col, top_pts, colors[col % 2]),
            (12 - col, bot_pts, colors[1 - col % 2]),
        ):
            gfxdraw.filled_polygon(surface, pts, color)
            closed = not state.game_over and is_closed(state.board, state.turn, point)
            gfxdraw.aapolygon(surface, pts, COLOR_CLOSED if closed else color)
    bar_x = BOARD_X + 6 * POINT_W
    pygame.draw.rect(surface, (60, 40, 22), (bar_x, BOARD_Y, BAR_W, BOARD_H))


def draw(surface, font_big, font_med, font_small):
    surface.fill(COLOR_BG)
    draw_board(surface)
    for point, stack in enumerate(state.board, start=1):
        if not stack:
            continue
        col, top = to_col_top(point)
        positions = stack_positions(col, top, len(stack))
        for center in positions:
            draw_checker(surface, center, stack[0])
        if len(stack) > MAX_VISIBLE:
            text_color = (30, 30, 30) if stack[0] == WHITE else (245, 245, 245)
            label = font_med.render(str(len(stack)), True, text_color)
            surface.blit(label, label.get_rect(center=positions[-1]))
        if state.selected == point:
            pygame.draw.circle(surface, COLOR_SELECTED, positions[-1], CHIP_R + 4, 3)
    targets = {
        dst for (src, dst), _ in state.legal if state.selected is not None and src == state.selected
    }
    for dst in targets - {OFF}:
        col, top = to_col_top(dst)
        count = len(state.board[dst - 1])
        center = stack_positions(col, top, count + 1)[-1]
        pygame.draw.circle(surface, COLOR_MOVE, center, CHIP_R + 4, 3)
    
    for player in (WHITE, BLACK):
        draw_off_tray(surface, font_small, player, player == state.turn and OFF in targets)
    
    for i, die in enumerate(state.dice):
        draw_die(surface, 40 + i * 56, 25, 48, die)
    draw_checker(surface, (350, 48), state.turn, radius=16)
    turn_text = font_med.render(f"Ход: {NAMES[state.turn]}", True, COLOR_TEXT)
    surface.blit(turn_text, (375, 35))
    tip = state.message or "Выбери шашку, затем подсвеченный пункт"
    surface.blit(font_small.render(tip, True, COLOR_TEXT_GRAY), (660, 40))
    hint = font_small.render("R — новая игра, Esc — выход", True, COLOR_TEXT_GRAY)
    surface.blit(hint, hint.get_rect(topright=(WIDTH - 20, 40)))

    mode_label = font_small.render(
        f"Режим: {AI_LEVEL_NAMES[state.ai_level]}    |    "
        "0 — вдвоём    1 — лёгкий    2 — средний    3 — сложный",
        True,
        COLOR_TEXT,
    )
    surface.blit(
        mode_label,
        mode_label.get_rect(center=(WIDTH // 2, HEIGHT - 23)),
    )
    
    if state.game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        surface.blit(overlay, (0, 0))
        win_text = font_big.render(f"Победа: {NAMES[state.winner]}!", True, COLOR_SELECTED)
        surface.blit(win_text, win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
        restart = font_med.render("R — новая игра", True, COLOR_TEXT)
        surface.blit(restart, restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40)))
