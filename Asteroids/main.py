import pygame
import sys
from logger import log_event
from constants import *
from logger import log_state
from player import *
from asteroidfield import *
from shot import *
def main():
    
    print("Starting Asteroids with pygame version: " + pygame.version.ver)

    print(f"Screen width: {SCREEN_WIDTH} \n Screen height: {SCREEN_HEIGHT}")

   
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock() 

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids, updatable, drawable)
    asteroid = Asteroid(SCREEN_WIDTH/4, SCREEN_HEIGHT/4, 20)

    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    Shot.containers = (shots, updatable, drawable)
    shot = Shot(player.position, player.velocity)

    dt = 0

    while True: 
        log_state()
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collide(asteroid):
                log_event("player_hit")
                sys.exit()
            for shot_s in shots:
                if asteroid.collide(shot_s):
                    log_event("asteroid_split")
                    asteroid.split()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        screen.fill((0, 0, 0))
       
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60)/1000 
        
    
    
    
       

if __name__ == "__main__":
    main()
