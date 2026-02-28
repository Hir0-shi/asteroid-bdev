from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        # call parent constructor with x, y, and PLAYER_RADIUS
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # override the draw method of CircleShape. It should take the screen object
    # as a parameter, and call pygame.draw.polygon()
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    # Add a new rotate method to the Player class. It takes one argument: dt
    #  When it's called, it should add PLAYER_TURN_SPEED * dt to the player's current rotation.
    # import PLAYER_TURN_SPEED
    def rotate(self, dt, direction):
        self.rotation += direction * PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # when the player tries to shoot
        self.shot_cooldown -= dt
        if self.shot_cooldown < 0:
            self.shot_cooldown = 0

        if keys[pygame.K_a]:
            # ?
            self.rotate(dt, -1)
        if keys[pygame.K_d]:
            # ?
            self.rotate(dt, +1)
        if keys[pygame.K_w]:
            # ?
            self.move(dt)
        if keys[pygame.K_s]:
            # ?
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            # self.shoot()
            # If the current value of the timer is greater than 0, prevent the
            # player from shooting.
            # Otherwise, set the timer equal to PLAYER_SHOOT_COOLDOWN_SECONDS.
            if self.shot_cooldown <= 0:
                self.shoot()
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
