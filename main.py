import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
# add player because draw player
from player import Player
# add asteroid modules
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
# shooting
from shot import Shot

def main():
    #print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # new clock object
    new_clock = pygame.time.Clock()
    dt = 0

    # Before the game loop starts, create two new empty groups in main.py
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # create a new empty pygame.sprite.Group for the asteroids.
    asteroids = pygame.sprite.Group()

    # shot group
    shots = pygame.sprite.Group()

    # Add the Player class to the updatable and drawable groups before the
    # player object instance is created.
    Player.containers = (updatable, drawable)

    #
    Asteroid.containers = (asteroids, updatable, drawable)

    # In the main.py file, import the AsteroidField class and set its static
    # containers field to only the updatable group (it's not drawable, and it's
                                                    # not an asteroid itself)
    AsteroidField.containers = (updatable,)

    Shot.containers = (shots, updatable, drawable)


    # create player
    # In your main function, instantiate a Player object. You can pass these
    # values to the constructor to spawn it in the middle of the screen:
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")


        # At the end of each iteration of the game loop, call the .tick()
        # method on the clock object, and pass it 60. It will pause the game
        # loop until 1/60th of a second has passed.

        # The .tick() method also returns the amount of time that has passed
        # since the last time it was called: the delta time. Divide the return
        # value by 1000 (to convert from milliseconds to seconds) and save it
        # into the dt variable we created earlier.
        dt = new_clock.tick(60) / 1000

        # player.draw(screen)dd
        # player.update(dt)
        # print(f"dt: {dt}")

        # Call the .update() method on the "updatable" group.
        updatable.update(dt)

        # After the "update" step in your game loop, iterate over all the
        # objects in your asteroids group.
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()


        # Add another collision check to the game loop. Loop over each
        # asteroid, and for each asteroid, loop over each shot.
        # # for asteroid in asteroids:
        # #     for shot in shots:
        # #         if shot.collides_with(asteroid):
        # #             log_event("asteroid_shot")
        # #             shot.kill()
        # #             asteroid.kill()

        # In the game loop in main.py, replace asteroid.kill() with asteroid.split().
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()  # CHANGED: split instead of kill


        # Loop over all "drawables" and .draw() them individually.
        for z in drawable:
            z.draw(screen)


        pygame.display.flip()


if __name__ == "__main__":
    main()
