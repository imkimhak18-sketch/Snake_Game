import random
from settings import GRID_SIZE


class Food:
    """Represents food in the game."""
    
    def __init__(self, screen_width, screen_height):
        """
        Initialize the food at a random location.
        
        Args:
            screen_width: Width of screen in pixels
            screen_height: Height of screen in pixels
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.x = 0
        self.y = 0
        self.spawn()
    
    def spawn(self, avoid_positions=None):
        """
        Spawn food at a random grid position.
        
        Args:
            avoid_positions: List of [x, y] positions to avoid (e.g., snake body)
        """
        if avoid_positions is None:
            avoid_positions = []
        
        max_x = self.screen_width // GRID_SIZE
        max_y = self.screen_height // GRID_SIZE
        
        # Keep generating random positions until one is not occupied by snake
        while True:
            self.x = random.randint(0, max_x - 1)
            self.y = random.randint(0, max_y - 1)
            
            if [self.x, self.y] not in avoid_positions:
                break
    
    def get_position(self):
        """Return the current position of the food."""
        return [self.x, self.y]
