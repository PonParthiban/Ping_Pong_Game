import pygame
from paddle import Paddle
from ball import Ball

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.width = screen.get_width()
        self.height = screen.get_height()
        
        # Create paddles
        self.left_paddle = Paddle(50, self.height // 2 - 50, 10, 100)
        self.right_paddle = Paddle(self.width - 60, self.height // 2 - 50, 10, 100)
        
        # Create ball
        self.ball = Ball(self.width // 2, self.height // 2, 10)
        
        # Scores
        self.left_score = 0
        self.right_score = 0
        self.font = pygame.font.Font(None, 74)
    
    def update(self):
        keys = pygame.key.get_pressed()
        
        # Left paddle controls (W/S)
        if keys[pygame.K_w]:
            self.left_paddle.move_up()
        if keys[pygame.K_s]:
            self.left_paddle.move_down(self.height)
        
        # Right paddle controls (UP/DOWN)
        if keys[pygame.K_UP]:
            self.right_paddle.move_up()
        if keys[pygame.K_DOWN]:
            self.right_paddle.move_down(self.height)
        
        # Update ball
        self.ball.update(self.width, self.height)
        
        # Check paddle collisions
        if self.ball.check_paddle_collision(self.left_paddle) or \
           self.ball.check_paddle_collision(self.right_paddle):
            self.ball.bounce_x()
        
        # Check scoring
        if self.ball.x < 0:
            self.right_score += 1
            self.ball.reset(self.width // 2, self.height // 2)
        elif self.ball.x > self.width:
            self.left_score += 1
            self.ball.reset(self.width // 2, self.height // 2)
    
    def render(self):
        self.screen.fill((0, 0, 0))
        
        # Draw paddles
        self.left_paddle.draw(self.screen)
        self.right_paddle.draw(self.screen)
        
        # Draw ball
        self.ball.draw(self.screen)
        
        # Draw scores
        left_text = self.font.render(str(self.left_score), True, (255, 255, 255))
        right_text = self.font.render(str(self.right_score), True, (255, 255, 255))
        self.screen.blit(left_text, (self.width // 4, 50))
        self.screen.blit(right_text, (3 * self.width // 4, 50))
        
        # Draw center line
        pygame.draw.aaline(self.screen, (255, 255, 255), 
                          (self.width // 2, 0), (self.width // 2, self.height))