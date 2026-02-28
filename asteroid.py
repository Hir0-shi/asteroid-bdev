from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # Immediately .kill() itself
        self.kill()

        # If the radius of the asteroid is less than or equal to
        # ASTEROID_MIN_RADIUS, just return; this was a small asteroid and we're
        # done.
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Otherwise, we need to spawn 2 new asteroids
        # Log the split
        log_event("asteroid_split")

        # Call random.uniform to generate a random angle between 20 and 50
        # degrees (be sure to import the standard random library at the top of
        # the file).
        angle = random.uniform(20, 50)

        # Call the .rotate method on the asteroid's velocity vector to create a
        # new vector representing the first new asteroids movement.
        velocity1 = self.velocity.rotate(angle)
        # Call the .rotate again for the second new asteroid, but this time
        # rotate it in the opposite direction (negative angle).
        velocity2 = self.velocity.rotate(-angle)

        # Compute the new radius of the smaller asteroids using the formula
        # old_radius - ASTEROID_MIN_RADIUS.
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Create two new Asteroid objects at the current asteroid position with
        # the new radius.
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Set the first's .velocity to the first new vector, but make it move
        # faster by scaling it up (multiplying) by 1.2.
        asteroid1.velocity = velocity1 * 1.2
        # Do the same for the second asteroid, but with the second new vector.
        asteroid2.velocity = velocity2 * 1.2
