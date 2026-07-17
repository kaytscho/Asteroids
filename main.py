import pygame
from constants import *
from logger import log_state, log_event
from player import *
from asteroid import *
from asteroidfield import *
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #Two Groups for Player class
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    #Group for Asteroids class
    asteroids = pygame.sprite.Group()

    #Group for AsteroidField class
    Asteroid_field_group = pygame.sprite.Group()

    #Group for Shot class
    shots = pygame.sprite.Group()


    #Add Player class to the two groups
    Player.containers = (updatable, drawable)

    #Add Asteroids class to the groups
    Asteroid.containers = (asteroids, updatable, drawable)

    #Add AsteroidField class to group
    AsteroidField.containers = (updatable,)

    #Add Shot class to group
    Shot.containers = (shots, updatable, drawable)

    #Player object
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #AsteroidField object
    asteroid_field = AsteroidField()

    clock = pygame.time.Clock()
    dt = 0.0 


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        # player.draw(screen) -> instest we will call the methods on the groups
        for drawings in drawable:
            drawings.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

        # player.update(dt) -> instead we will call the methods on the groups
        updatable.update(dt)
        
        for astero in asteroids:
            if player.collides_with(astero):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(astero):
                    log_event("asteroid_shot")
                    astero.split()
                    shot.kill()

if __name__ == "__main__":
    main()
