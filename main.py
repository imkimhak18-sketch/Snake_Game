"""
Snake Game - Main Entry Point

A classic Snake Game built with Python and tkinter.
Control the snake with arrow keys to eat food and grow longer.
Avoid hitting walls and yourself!

Controls:
  - Arrow Keys: Move the snake
  - R: Restart game (when game over)
  - ESC: Quit game

No external dependencies required - uses tkinter (built-in)!
"""

from game import run_game


def main():
    """Start the game."""
    run_game()


if __name__ == "__main__":
    main()
