# Snake Game

A classic **Snake Game** built with Python and tkinter. This project demonstrates game development concepts including graphics, keyboard controls, collision detection, and object-oriented programming.

## 🎮 Features

- ✅ Smooth snake movement with arrow key controls
- ✅ Food spawning system
- ✅ Score tracking and high score management
- ✅ Collision detection (walls and self)
- ✅ Dynamic difficulty (speed increases as snake grows)
- ✅ Game over screen with restart option
- ✅ Clean, object-oriented code structure
- ✅ **No external dependencies** - Uses tkinter (built-in with Python)

## 🛠 Technologies

- **Language:** Python 3.x
- **Library:** tkinter (built-in)
- **Concepts:** OOP, Game Loops, Event Handling, Collision Detection

## 📋 Requirements

- Python 3.6+ (tkinter comes pre-installed)
- No external packages required!

## 🚀 Installation

1. Clone or download this repository
2. No installation needed! Python comes with tkinter by default.

## ▶️ How to Run

```bash
python main.py
```

## 🎮 How to Play

1. Use **Arrow Keys** to control the snake's direction
2. Eat the **red food** to grow longer and earn points
3. Avoid hitting the **walls** or **your own body**
4. The snake speeds up as you eat more food
5. When game over, press **R** to restart or **ESC** to quit

## 📁 Project Structure

```
snake-game/
├── main.py           # Entry point - starts the game
├── settings.py       # Game configuration and constants
├── game.py           # Main game class with game loop
├── snake.py          # Snake class
├── food.py           # Food class
├── README.md         # Project documentation
├── assets/           # Game assets (images, sounds)
│   ├── images/
│   └── sounds/
└── screenshots/      # Game screenshots
```

## 📚 Class Structure

### Snake Class

- **Responsibilities:** Movement, growth, collision detection
- **Methods:** `move()`, `grow()`, `change_direction()`, `check_collision()`, `draw()`

### Food Class

- **Responsibilities:** Random spawning, drawing
- **Methods:** `spawn()`, `draw()`, `get_position()`

### Game Class

- **Responsibilities:** Game loop, state management, collision checking
- **Methods:** `run()`, `update()`, `draw()`, `reset_game()`, `handle_events()`

## 🎓 Skills Demonstrated

- Python fundamentals and OOP
- Game development concepts
- Pygame library usage
- Event handling and keyboard controls
- Collision detection algorithms
- Game state management
- Problem-solving

## 🔄 Version History

### Version 1 (Current - Basic Snake)

- ✅ Snake movement
- ✅ Food system
- ✅ Score tracking
- ✅ Game over detection
- ✅ Restart functionality

### Version 2 (Planned - Intermediate)

- Snake grows smoothly
- Better UI with statistics
- Increasing difficulty levels
- Pause functionality

### Version 3 (Planned - Portfolio Ready)

- Main menu screen
- High score file persistence
- Sound effects
- Background music
- Visual improvements

### Version 4 (Planned - Advanced)

- Multiple difficulty levels
- Different game maps
- Obstacles
- Power-ups

## 🎯 Future Improvements

- Add obstacles to make the game more challenging
- Implement power-ups (invincibility, slow motion, etc.)
- Save high scores to a file
- Add difficulty settings
- Create a main menu
- Add sound effects and background music
- Implement pause functionality
- Add leaderboard system
- Mobile version support

## 💡 Learning Outcomes

By building this project, you'll learn:

- How to structure a game with classes
- How to implement a game loop
- Event-driven programming
- Collision detection algorithms
- State management
- Working with external libraries

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and add your own features or improvements!

---

**Enjoy the game! 🐍**
