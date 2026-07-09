import tkinter as tk
from tkinter import messagebox
from snake import Snake
from food import Food
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE, BLACK, WHITE, YELLOW,
    BASE_FPS, GAME_RUNNING, GAME_OVER
)


class Game:
    """Main game class that manages game logic and state using tkinter."""
    
    def __init__(self, root):
        """Initialize the game."""
        self.root = root
        self.root.title("Snake Game")
        self.root.resizable(False, False)
        
        # Canvas for drawing
        self.canvas = tk.Canvas(root, width=SCREEN_WIDTH, height=SCREEN_HEIGHT, bg='black')
        self.canvas.pack()
        self.canvas.focus_set()
        
        # Bind keyboard events to root window (more reliable)
        self.root.bind("<Up>", lambda e: self.handle_key_event('Up'))
        self.root.bind("<Down>", lambda e: self.handle_key_event('Down'))
        self.root.bind("<Left>", lambda e: self.handle_key_event('Left'))
        self.root.bind("<Right>", lambda e: self.handle_key_event('Right'))
        self.root.bind("<KeyPress-r>", lambda e: self.handle_key_event('r'))
        self.root.bind("<KeyPress-R>", lambda e: self.handle_key_event('r'))
        self.root.bind("<Escape>", lambda e: self.handle_key_event('Escape'))
        
        # Game state
        self.snake = None
        self.food = None
        self.score = 0
        self.high_score = 0
        self.frame_count = 0
        self.speed = BASE_FPS
        self.game_state = GAME_RUNNING
        self.running = True
        
        self.reset_game()
        
        # Start game loop
        self.game_loop()
    
    def reset_game(self):
        """Reset the game to initial state."""
        # Initialize snake in the middle of the screen
        start_x = (SCREEN_WIDTH // GRID_SIZE) // 2
        start_y = (SCREEN_HEIGHT // GRID_SIZE) // 2
        self.snake = Snake(start_x, start_y)
        
        # Spawn food
        self.food = Food(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.food.spawn(self.snake.body)
        
        # Reset score and state
        self.score = 0
        self.game_state = GAME_RUNNING
        self.frame_count = 0
        self.speed = BASE_FPS
        self.root.focus_set()
    
    def handle_key_event(self, key):
        """Handle keyboard input."""
        # Arrow keys for snake movement
        if key == 'Up':
            self.snake.change_direction([0, -1])
        elif key == 'Down':
            self.snake.change_direction([0, 1])
        elif key == 'Left':
            self.snake.change_direction([-1, 0])
        elif key == 'Right':
            self.snake.change_direction([1, 0])
        
        # R to restart
        elif key == 'r' and self.game_state == GAME_OVER:
            self.reset_game()
        
        # ESC to quit
        elif key == 'Escape':
            self.running = False
            self.root.quit()
    
    def update(self):
        """Update game logic."""
        if self.game_state != GAME_RUNNING:
            return
        
        self.frame_count += 1
        
        # Move snake at regular intervals based on speed
        if self.frame_count >= (60 // self.speed):
            self.snake.move()
            self.frame_count = 0
            
            # Check collision with walls or self
            if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
                self.game_state = GAME_OVER
                if self.score > self.high_score:
                    self.high_score = self.score
                return
            
            # Check collision with food
            if self.snake.body[0] == self.food.get_position():
                self.snake.grow()
                self.score += 10
                self.food.spawn(self.snake.body)
                # Increase speed slightly (max 20 FPS)
                if self.speed < 20:
                    self.speed = min(20, self.speed + 0.5)
    
    def draw(self):
        """Draw everything on the canvas."""
        self.canvas.delete("all")
        
        # Draw snake
        self._draw_snake()
        
        # Draw food
        self._draw_food()
        
        # Draw UI
        self._draw_ui()
        
        # Draw game over screen
        if self.game_state == GAME_OVER:
            self._draw_game_over()
    
    def _draw_snake(self):
        """Draw the snake."""
        # Draw body
        for segment in self.snake.body[1:]:
            x1 = segment[0] * GRID_SIZE
            y1 = segment[1] * GRID_SIZE
            x2 = x1 + GRID_SIZE - 2
            y2 = y1 + GRID_SIZE - 2
            self.canvas.create_rectangle(x1, y1, x2, y2, fill='lime', outline='lime')
        
        # Draw head (different color)
        if self.snake.body:
            head = self.snake.body[0]
            x1 = head[0] * GRID_SIZE
            y1 = head[1] * GRID_SIZE
            x2 = x1 + GRID_SIZE - 2
            y2 = y1 + GRID_SIZE - 2
            self.canvas.create_rectangle(x1, y1, x2, y2, fill='#00cc00', outline='#00cc00')
    
    def _draw_food(self):
        """Draw the food."""
        food_pos = self.food.get_position()
        x1 = food_pos[0] * GRID_SIZE
        y1 = food_pos[1] * GRID_SIZE
        x2 = x1 + GRID_SIZE - 2
        y2 = y1 + GRID_SIZE - 2
        self.canvas.create_rectangle(x1, y1, x2, y2, fill='red', outline='red')
    
    def _draw_ui(self):
        """Draw UI elements."""
        # Score
        self.canvas.create_text(20, 20, text=f"Score: {self.score}", 
                               fill='white', font=('Arial', 14), anchor='nw')
        
        # High score
        self.canvas.create_text(20, 50, text=f"High: {self.high_score}", 
                               fill='yellow', font=('Arial', 10), anchor='nw')
        
        # Length
        self.canvas.create_text(SCREEN_WIDTH - 20, 20, 
                               text=f"Length: {self.snake.get_length()}", 
                               fill='white', font=('Arial', 10), anchor='ne')
    
    def _draw_game_over(self):
        """Draw game over screen."""
        # Semi-transparent overlay
        self.canvas.create_rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, 
                                    fill='black', stipple='gray50')
        
        # Game Over text
        self.canvas.create_text(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60,
                               text="GAME OVER", fill='yellow', 
                               font=('Arial', 28, 'bold'))
        
        # Final score
        self.canvas.create_text(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                               text=f"Final Score: {self.score}", fill='white',
                               font=('Arial', 18))
        
        # Restart instruction
        self.canvas.create_text(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60,
                               text="Press R to Restart or ESC to Quit", 
                               fill='yellow', font=('Arial', 12))
    
    def game_loop(self):
        """Main game loop."""
        if self.running:
            self.update()
            self.draw()
            self.root.after(17, self.game_loop)  # ~60 FPS (1000ms / 60 ≈ 17ms)
        else:
            self.root.quit()


def run_game():
    """Start the game."""
    root = tk.Tk()
    game = Game(root)
    root.mainloop()
