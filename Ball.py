from pygame import *
from random import choice
WIDTH, HEIGHT = 1400, 760

class Ball:
    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.speed_x = 6 * choice([-1, 1])
        self.speed_y = 6 * choice([-1, 1])

        self.rect = Rect(x - radius, y - radius, radius * 2, radius * 2)

    def movement(self):
        self.x += self.speed_x
        self.y += self.speed_y

        self.rect.center = (self.x, self.y)

        if self.rect.top <= 10 or self.rect.bottom >= HEIGHT-10:
            self.speed_y *= -1

    def draw(self, surface):
        draw.circle(surface, self.color, (self.x, self.y), self.radius)

    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.rect.center = (self.x, self.y)
        self.speed_x = 6 * choice([-1, 1])
        self.speed_y = 6 * choice([-1, 1])