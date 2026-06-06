import circleshape
import pygame
import constants
from logger import log_state
from logger import log_event
import random
class Asteroid(circleshape.CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, constants.LINE_WIDTH)
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius > constants.ASTEROID_MIN_RADIUS :
            log_event("asteroid_split")
            #random.uniform(20,50)
            
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS 

            rand = random.uniform(20, 50)
            vect_1 = self.velocity.rotate(rand)
            ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
            ast_1.velocity = vect_1*1.2 

            rand = random.uniform(-50, -20)
            vect_2 = self.velocity.rotate(rand)
            ast_2 = Asteroid(self.position.x, self.position.y, new_radius)
            ast_2.velocity = vect_2 * 1.2

           

        else:
            return 