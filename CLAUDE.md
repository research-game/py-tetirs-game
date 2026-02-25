# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A single-file Tetris game built with Python and Pygame. All game logic, rendering, and state management is contained in `tetris.py`.

## Running the Game

```bash
pip install pygame
python tetris.py
```

## Controls

- **Arrow keys**: Move piece left/right/down
- **Up arrow**: Rotate piece
- **R**: Restart game (when game over)
- **Window close**: Quit

## Architecture

The codebase uses two main classes:

- **`Piece`**: Represents a single tetromino - stores position (x, y), shape, color, and handles rotation
- **`Tetris`**: Main game class - manages the board (2D grid), current piece, collision detection, line clearing, score/level system, and rendering

Game loop in `main()` handles input events and timing. Fall speed increases as level increases (500ms base, -50ms per level, minimum 100ms).

## Dependencies

- Python 3.x
- pygame
