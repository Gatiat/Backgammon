# state.py
# Ответсвенный: Клещевич Лев (Разработчик)
# Глобальное состояние игры.

board = []
off = {}
turn = 1 # 1-белые 2-черные
dice = []
head_used = 0
max_head = 1
selected = None
legal = []
game_over = False
winner = None
message = ""
ai_level = 0
