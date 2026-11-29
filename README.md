# Длинные нарды
Групповой проект по Git. Игра «Длинные нарды» с графическим интерфейсом.

<p align="center">
  <img src="assets/view_game.gif" alt="Демо" width="600">
</p>

## Роли участников

| Участник | Роль | Зона ответственности | Ветки |
|---|---|---|---|
| Клещевич Лев | Разработчик | Код игры: логика, графика | core-game, ui-graphics |
| Гатиатуллин Эльдар | Git-редактор | Документация, выпуск версий | integration, docs |

## Структура файлов и веток проекта
```text
backgammon/
│
├── main
│     ├── .gitignore
│     ├── README.md
│     ├── LICENSE
│     ├── assets/
│     │     └── view_game.gif
│     ├── main.py 
│     ├── settings.py 
│     ├── state.py
│     ├── game_logic.py 
│     └── ui_render.py 
│
├── feature/core-game → ЛОГИКА ИГРЫ
│     ├── state.py (глобальное состояние игры)
│     └── game_logic.py (правила ходов, кубики, выброс)
├── feature/ui-graphics → ГРАФИКА И ИНТЕРФЕЙС
│     ├── settings.py (константы: размеры, цвета)
│     └── ui_render.py (отрисовка доски, шашек, кубиков)
├── feature/integration → СБОРКА ПРОЕКТА
│     └── main.py (точка входа, игровой цикл)
└── feature/docs → ДОКУМЕНТАЦИЯ
      ├── README.md (инструкция по запуску, описание)
      └── assets/ (GIF с демонстрацией игры)
```

## Как запустить игру

### Требования
- **[Python 3.13+](https://www.python.org/downloads/)**
- **Pygame** 

### 1. Скачай проект

 **Вариант А — через Git (рекомендуется):**
  ```bash
  git clone https://github.com/Gatiat/Backgammon.git
  cd Backgammon
  ```
 **Вариант Б — через ZIP:**
1) На главной странице репозитория нажми зеленую кнопку Code → Download ZIP.
2) Распакуй архив в любую папку.
3) Открой терминал (или командную строку) в этой папке.

### 2. Установи Pygame

  В терминале (в папке проекта) выполни:
  ```bash
  pip install pygame
  ```
  Если pip не найден — попробуй ```pip3 install pygame``` или ```python -m pip install pygame```

### 3. Запусти игру
  ```bash
  python main.py
  ```
  На Windows иногда нужно ```py main.py``` или ```python3 main.py``` или же просто нажать два раза по файл ```main.py``` в папке игры.

## Управление
---
- Мышь — выбрать шашку и сделать ход.
- R — новая игра.
- Esc — выход.

## Лицензия
- **Лицензия**: [MIT License](LICENSE)
