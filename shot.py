from circleshape import CircleShape
import pygame

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, 5)

    def draw(self, screen):
        color = "red"
        pygame.draw.circle(screen, color, self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt