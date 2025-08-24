from circleshape import CircleShape
import pygame
from constants import *
import random

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,pygame.Color(255,255,255),self.position,self.radius,2)

    def update(self, dt):
        self.position += (self.velocity*dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        first_asteroid_vector = self.velocity.rotate(random.uniform(20,50))
        second_asteroid_vector = self.velocity.rotate(-random.uniform(20,50))

        first_asteroid = Asteroid(self.position.x,self.position.y,(self.radius-ASTEROID_MIN_RADIUS))
        first_asteroid.velocity = first_asteroid_vector*1.2
        second_asteroid = Asteroid(self.position.x,self.position.y,(self.radius - ASTEROID_MIN_RADIUS))
        second_asteroid.velocity = second_asteroid_vector *1.2