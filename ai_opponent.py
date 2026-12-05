# ai_opponent.py
# Ответственный: Клещевич Лев (Разработчик)
# Описание: функции ИИ для выбора хода и оценки позиции.
import random
import state
from settings import *
from game_logic import *

def ai_position_score(position):
    on_board = 0
    score = 0

    for point, stack in enumerate(position, start=1):
        if not stack or stack[0] != BLACK:
            continue

        count = len(stack)
        progress = route_index(BLACK, point)
        on_board += count
        score += count * progress

        if progress >= 18:
            score += 4 * count  
        if progress > 0:
            score += 2  

    if on_board == 0:
        return 10_000 

    return score + 32 * (TOTAL - on_board)


def choose_ai_move():
    if not state.legal:
        return None

    if state.ai_level == 1:
        return random.choice(state.legal)

    if state.ai_level == 2:
        return max(
            state.legal,
            key=lambda item: ai_position_score(
                apply_move_to(state.board, BLACK, item[0])
            ),
        )

    allowed = set(state.legal)
    longest = 0
    final_positions = {}

    for sequence in all_sequences(
        state.board, BLACK, state.dice, state.head_used, state.max_head
    ):
        if not sequence or sequence[0] not in allowed:
            continue

        length = len(sequence)
        if length < longest:
            continue
        if length > longest:
            longest = length
            final_positions.clear()

        position = state.board
        for move, die in sequence:  
            position = apply_move_to(position, BLACK, move)

        key = tuple(tuple(stack) for stack in position)
        final_positions.setdefault(key, sequence[0])

    if not final_positions:
        return random.choice(state.legal)

    shortlist = sorted(
        final_positions, key=ai_position_score, reverse=True
    )[:8]

    def score_with_white_mobility(position):
        white_moves = sum(
            1
            for die in range(1, 7)
            for _ in get_moves_for_die(position, WHITE, die, 0, 1)
        )
        return ai_position_score(position) - 0.5 * white_moves

    best = max(shortlist, key=score_with_white_mobility)
    return final_positions[best]
