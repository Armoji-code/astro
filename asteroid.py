import pygame
import random
from circleshape import *
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rot = random.uniform(20, 50)
        new_vec1 = self.velocity.rotate(rot)
        new_vec2 = self.velocity.rotate(-rot)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        one_asteroid = Asteroid(self.position.x, self.position.y, new_rad)
        two_asteroid = Asteroid(self.position.x, self.position.y, new_rad)
        one_asteroid.velocity = new_vec1 * 1.2
        two_asteroid.velocity = new_vec2 * 1.2



