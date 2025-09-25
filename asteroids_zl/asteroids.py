import random
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        super().draw(screen)
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
        
    def update(self, dt):
         self.position += (self.velocity * dt)
         
    def split(self):
        original_velocity = self.velocity.copy()
        original_x = self.position.x
        original_y = self.position.y
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = random.uniform(20, 50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_asteroid = Asteroid(original_x, original_y, new_radius)
            second_asteroid = Asteroid(original_x, original_y, new_radius)
            first_asteroid.velocity = original_velocity.rotate(random_angle) * 1.2
            second_asteroid.velocity = original_velocity.rotate(-random_angle) * 1.2