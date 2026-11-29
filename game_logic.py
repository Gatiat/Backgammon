# game_logic.py
# Ответственный: Клещевич Лев (Разработчик)
# Логика игры: правила ходов, выпадения кубиков, проверка выброса.
import random
import state
from settings import *


def opponent(player):
    return BLACK if player == WHITE else WHITE


def head_point(player):
    return 24 if player == WHITE else 12


def route_index(player, point):
    return (24 - point) % 24 if player == WHITE else (12 - point) % 24


def route_point(player, index):
    if player == WHITE:
        res = (24 - index) % 24
    else:
        res = (12 - index) % 24
    if res <= 0:
        res += 24
    return res


def new_game():
    state.board = [[] for _ in range(24)]
    for player in (WHITE, BLACK):
        state.board[head_point(player) - 1] = [player] * TOTAL
    state.off = {WHITE: 0, BLACK: 0}
    state.turn = WHITE
    state.selected = None
    state.game_over = False
    state.winner = None
    begin_turn()


def begin_turn():
    state.head_used = 0
    state.message = ""
    for _ in range(20):
        a, b = random.randint(1, 6), random.randint(1, 6)
        state.dice = [a] * 4 if a == b else [a, b]
        state.max_head = 2 if a == b else 1
        state.legal = calc_legal()
        if state.legal:
            return
        state.message = f"{NAMES[state.turn]}: нет ходов, пропуск"
        state.turn = opponent(state.turn)
    state.dice = []
    state.legal = []
    state.message = "Нет доступных ходов. R — новая игра"


def is_closed(position, player, point):
    stack = position[point - 1]
    return len(stack) >= 2 and stack[0] != player


def can_land(position, player, point):
    stack = position[point - 1]
    return not stack or stack[0] == player


def can_bear_off(position, player, point, die):
    index = route_index(player, point)
    own_indices = [
        route_index(player, p)
        for p, stack in enumerate(position, start=1)
        if stack and stack[0] == player
    ]
    if index < 18 or any(i < 18 for i in own_indices):
        return False
    need = 24 - index
    return die == need or (
        die > need and not any(i < index for i in own_indices)
    )


def get_moves_for_die(position, player, die, used, limit):
    for src, stack in enumerate(position, start=1):
        if not stack or stack[0] != player:
            continue
        if src == head_point(player) and used >= limit:
            continue
        start = route_index(player, src)
        end = start + die
        if end >= 24:
            if can_bear_off(position, player, src, die):
                yield src, OFF
            continue
        dst = route_point(player, end)
        if not can_land(position, player, dst):
            continue
        yield src, dst


def apply_move_to(position, player, move):
    result = [stack.copy() for stack in position]
    src, dst = move
    result[src - 1].pop()
    if dst != OFF:
        result[dst - 1].append(player)
    return result


def all_sequences(position, player, remaining_dice, used, limit):
    head = head_point(player)

    def visit(current, remaining, used_from_head, sequence):
        found = False
        for die in dict.fromkeys(remaining):
            for move in get_moves_for_die(
                current, player, die, used_from_head, limit
            ):
                found = True
                rest = remaining.copy()
                rest.remove(die)
                yield from visit(
                    apply_move_to(current, player, move),
                    rest,
                    used_from_head + int(move[0] == head),
                    sequence + [(move, die)],
                )
        if not found:
            yield sequence

    return visit(position, list(remaining_dice), used, [])


def calc_legal():
    if not state.dice:
        return []
    sequences = list(all_sequences(state.board, state.turn, state.dice, state.head_used, state.max_head))
    longest = max(map(len, sequences), default=0)
    if longest == 0:
        return []
    first_moves = list(dict.fromkeys(
        seq[0] for seq in sequences if len(seq) == longest
    ))
    if longest == 1 and len(set(state.dice)) > 1:
        high = max(state.dice)
        high_moves = [item for item in first_moves if item[1] == high]
        if high_moves:
            return high_moves
    return first_moves


def do_move(move, die):
    src, dst = move
    state.board[src - 1].pop()
    if dst == OFF:
        state.off[state.turn] += 1
    else:
        state.board[dst - 1].append(state.turn)
    if src == head_point(state.turn):
        state.head_used += 1
    state.dice.remove(die)
    state.selected = None
    if state.off[state.turn] == TOTAL:
        state.game_over = True
        state.winner = state.turn
        state.legal = []
        return
    state.legal = calc_legal()
    if not state.legal:
        state.turn = opponent(state.turn)
        begin_turn()
