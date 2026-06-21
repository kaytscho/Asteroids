import pygame
from constants import *
from logger import log_state
from player import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #Two Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    #Add Player class to the two groups
    Player.containers = (updatable, drawable)

    #Player object
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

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
        
if __name__ == "__main__":
    main()
