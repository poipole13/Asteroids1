
import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)   
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            rotation =random.uniform(20, 50)
            velocity1 = self.velocity.rotate(rotation)
            velocity2 = self.velocity.rotate(-rotation)
            Asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            Asteroid1 = Asteroid(self.position.x, self.position.y, Asteroid_radius)
            Asteroid2 = Asteroid(self.position.x, self.position.y, Asteroid_radius)
            Asteroid1.velocity = velocity1 * 1.2
            Asteroid2.velocity = velocity2 * 1.2
