import pygame
import random

class Ball:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.speed_x = 5 * random.choice([-1, 1])
        self.speed_y = 5 * random.choice([-1, 1])
    
    def update(self, screen_width, screen_height):
        self.x += self.speed_x
        self.y += self.speed_y
        
        # Bounce off top and bottom
        if self.y - self.radius <= 0 or self.y + self.radius >= screen_height:
            self.speed_y *= -1
    
    def bounce_x(self):
        self.speed_x *= -1
    
    def check_paddle_collision(self, paddle):
        ball_rect = pygame.Rect(self.x - self.radius, self.y - self.radius,
                               self.radius * 2, self.radius * 2)
        return ball_rect.colliderect(paddle.get_rect())
    
    def reset(self, x, y):
        self.x = x
        self.y = y
        self.speed_x = 5 * random.choice([-1, 1])
        self.speed_y = 5 * random.choice([-1, 1])
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), (int(self.x), int(self.y)), self.radius)