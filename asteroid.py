import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame

from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random.uniform(20, 50)
        v1 =self.velocity.rotate(1)
        v2 =self.velocity.rotate(-1)
        self.radius -= ASTEROID_MIN_RADIUS

        Asteroid(self.position.x, self.position.y, self.radius).velocity = v1*1.2   

        Asteroid(self.position.x, self.position.y, self.radius).velocity = v2*1.2
