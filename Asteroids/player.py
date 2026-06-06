import pygame
import circleshape
import constants
from shot import *
class Player(circleshape.CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5

        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right

        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += constants.PLAYER_TURN_SPEED * dt
    
    def update(self, dt: float) -> None:
        self.cooldown -= dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.cooldown <= 0:
                self.shoot()
                self.cooldown = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
       


    def move(self,dt):
        unit_v = pygame.Vector2(0, 1)
        rotared_v = unit_v.rotate(self.rotation)
        rotated_with_speed = rotared_v * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed
    
    def shoot(self):
        shot = Shot(self.position, self.velocity)
        unit_v = pygame.Vector2(0, 1)
        rotared_v = unit_v.rotate(self.rotation)
        shot.velocity = rotared_v * constants.SHOT_SPEED
        return shot
