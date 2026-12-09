import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    # asteroids group
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    asteroidObject = AsteroidField()

    #shot group
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)



    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)

        for obj in asteroids:
             if player.collides_with(obj):
                 log_event("player_hit")
                 print("Game over!")
                 sys.exit()
        for ast in asteroids:
            for shot in shots:
                if Asteroid.collides_with(ast, shot):
                    log_event("asteroid_shot")
                    # Asteroid.split(shot)
                    Asteroid.split(ast)
                    pygame.sprite.Sprite.kill(shot)
                    # pygame.sprite.Sprite.kill(ast)


        
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        
    # print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")



if __name__ == "__main__":
    main()
