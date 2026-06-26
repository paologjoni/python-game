# 🤠 High Noon

> *A 2D top-down western shooter. Draw fast, aim true, don't miss.*

---

## Overview

High Noon is an arcade-style shooter built with Pygame. You're a lone gunslinger dropped in a saloon — hat-wearing enemies spawn around you, and every second they're alive their charge bar fills. When it hits zero, you're dead. Shoot them fast, manage your 6-shot revolver, and dodge the tumbleweeds rolling through.

The longer you survive, the harder it gets — enemies shrink, charge faster, and the gaps between shots get punished harder.

---

## Gameplay

```
┌──────────────────────────────────┐
│  [Time: 00]          [Ammo: 6]   │
│                                  │
│     🌵   👒 ←enemy              │
│         [charge bar]             │
│                                  │
│           🤠 ←you               │
│                                  │
│      🌾 ←tumbleweed              │
└──────────────────────────────────┘
```

- Enemies spawn at random positions on screen
- Each enemy has a **charge bar** — if it fills, game over
- Shoot the enemy to reset the bar and spawn a new one
- Miss shots and you burn ammo — run out and you're forced to reload
- Tumbleweeds roll through periodically — one touch and you're dead

---

## Controls

| Key / Input | Action |
|---|---|
| `W A S D` | Move |
| `Left Click` | Shoot |
| `S` (start menu) | Start game |
| `H` (start menu) | Help screen |

> **Important:** You can only shoot in the direction you're facing. If the enemy is behind you, you'll miss even on a perfect click.

---

## Scoring

Your final score is:

```
Score = Survival Time + Hit Bonus
```

- Each enemy kill adds points based on how much charge they had left
- Faster kills = more points
- Enemies get progressively smaller and faster over time

---

## Installation

**Requirements:**
- Python 3.x
- Pygame

```bash
pip install pygame
```

**Run the game:**

```bash
python main.py
```

Make sure the `images/` folder is in the same directory as `main.py` — all assets load from there.

---

## Project Structure

```
high-noon/
├── main.py
└── images/
    ├── background.jpg
    ├── Start_menu.png
    ├── saloon_background.jpeg
    ├── main_character_up.png
    ├── main_character_down.png
    ├── main_character_left.png
    ├── main_character_right.png
    ├── Cappello_messicano_blu_2.png
    ├── Cappello_messicano_rosso_2.png
    ├── Cappello_messicano_verde2.png
    ├── Rotolacampo.png
    └── Amigo.ttf
```

---

## Built With

- [Python](https://www.python.org/)
- [Pygame](https://www.pygame.org/)

---

*High Noon — draw or die.*
