import circleshape
import pygame
from constants import SHOT_RADIUS, SHOT_SPEED

class Shot(circleshape.CircleShape):
    def __init__(self, position, velocity):
        super().__init__(position, velocity, radius=SHOT_RADIUS)
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 0, 0), self.position, self.radius)
    def update(self, dt):
        self.position += self.velocity * dt

