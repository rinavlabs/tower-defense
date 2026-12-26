# Star Wars Tower Defense

A Star Wars-themed tower defense game built with Python and CMU Graphics, featuring four playable maps, five tower types, unique enemy mechanics, and 20 waves of progressively challenging gameplay.

## Overview

Defend the galaxy by strategically deploying towers to stop waves of Separatist droids from reaching the end of their paths. Choose from different maps, manage your coins, upgrade your defenses, and adapt your strategy as enemy waves become increasingly difficult.

The game combines path-based enemy movement, tower targeting, projectile mechanics, resource management, and wave progression in an interactive game built from scratch.

## Features

- **Four Playable Maps:** Battle across Tatooine, Coruscant, Geonosis, and Naboo, each with distinct paths, backgrounds, and environmental decorations.
- **Five Tower Types:** Deploy Clone Troopers, Jedi Knights, AT-AT Walkers, Force Slow towers, and Jedi Starfighters, each with different costs, ranges, damage, and attack mechanics.
- **Four Enemy Types:** Face Battle Droids, shielded Droidekas, MagnaGuards, and the Separatist Dreadnought boss.
- **20 Waves of Progression:** Enemy quantities, health, and movement speed scale with wave progression, introducing tougher enemy combinations and boss encounters.
- **Tower Upgrades:** Upgrade towers up to three levels, improving damage, range, and attack speed.
- **Resource Management:** Earn coins by defeating enemies and clearing waves, then allocate resources toward new towers and upgrades.
- **Special Tower Mechanics:** Jedi Knights use area attacks, Force Slow towers reduce enemy movement speed, and Jedi Starfighters orbit their deployment points while attacking enemies.
- **Strategic Tower Placement:** Placement restrictions prevent towers from overlapping paths, map boundaries, or other towers.

## Controls

| Action | Control |
|---|---|
| Start game | Click Start |
| Select map | Click a map |
| Select tower | Click shop option or press 1–5 |
| Place tower | Click an available location |
| Upgrade tower | Click an existing tower |
| Start next wave | Click Start Wave or press Space |
| Quit to title screen | Click Quit |
| Return after game over | Click anywhere |

## Technologies

- Python
- CMU Graphics
- `random` and `math` standard libraries

## Getting Started

### Requirements
- Python
- CMU Graphics library (`cmu_graphics`)

### Run the game

1. Clone the repository:
   ```bash
   git clone https://github.com/rinavlabs/clone-wars-defense.git
   ```
2. Navigate to the project directory:
   ```bash
   cd tower-defense
   ```
3. Run the game:
   ```bash
   python main.py
   ```

The game opens in an 800 × 800 window.

## Gameplay Video

[Watch the gameplay demonstration](https://drive.google.com/file/d/1FEF3OkGLrJaBZeZYEO_E0WL0qBU90-i0/view?usp=sharing)

## Development and Acknowledgments

This project was developed as part of a Python programming assignment.

I used Claude (Anthropic) and Kiro AI Assistant during development for brainstorming, debugging, code assistance, gameplay design, and reviewing game mechanics. The project also uses concepts and drawing functions from CMU Graphics and the CMU 15-112 course materials.

Additional details about AI assistance and external resources are documented in `citations.txt`.

## Disclaimer

This is an unofficial, non-commercial Star Wars fan project created for educational purposes. Star Wars names and related intellectual property belong to their respective owners. This project is not affiliated with or endorsed by Lucasfilm or Disney.
