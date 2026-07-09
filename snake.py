from settings import GRID_SIZE


class Snake:
    """Represents the snake in the game."""
    
    def __init__(self, start_x, start_y):
        """
        Initialize the snake with a starting position.
        
        Args:
            start_x: Starting x position (in grid units)
            start_y: Starting y position (in grid units)
        """
        # Body is a list of [x, y] positions, head is first element
        self.body = [[start_x, start_y], [start_x - 1, start_y], [start_x - 2, start_y]]
        self.direction = [1, 0]  # Moving right by default
        self.grow_pending = False
    
    def move(self):
        """Move the snake in the current direction."""
        # Calculate new head position
        head_x = self.body[0][0] + self.direction[0]
        head_y = self.body[0][1] + self.direction[1]
        
        # Add new head
        self.body.insert(0, [head_x, head_y])
        
        # Remove tail if not growing
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False
    
    def grow(self):
        """Mark the snake to grow on next move."""
        self.grow_pending = True
    
    def change_direction(self, new_direction):
        """
        Change the snake's direction.
        Prevents the snake from reversing into itself.
        
        Args:
            new_direction: New direction as [dx, dy]
        """
        # Don't allow reversing direction
        if [new_direction[0] * -1, new_direction[1] * -1] != self.direction:
            self.direction = new_direction
    
    def check_collision(self, screen_width, screen_height):
        """
        Check if snake collided with walls or itself.
        
        Args:
            screen_width: Width of screen in grid units
            screen_height: Height of screen in grid units
            
        Returns:
            True if collision detected, False otherwise
        """
        head = self.body[0]
        
        # Check wall collision
        if head[0] < 0 or head[0] >= screen_width // GRID_SIZE or \
           head[1] < 0 or head[1] >= screen_height // GRID_SIZE:
            return True
        
        # Check self collision (skip head itself)
        if head in self.body[1:]:
            return True
        
        return False
    
    def get_length(self):
        """Return the current length of the snake."""
        return len(self.body)
