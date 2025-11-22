from pygame import *

HEIGHT = 760

class Paddle:
    def __init__(self, x, y, width, height, color, speed = 6):
        self.rect = Rect(x, y, width, height)
        self.color = color
        self.speed = speed

    def movement(self, keys, key_up, key_down):
        if keys[key_up] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[key_down] and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed

    def draw(self, surface):
        draw.rect(surface, self.color, self.rect)

    def stolk(self, ball):
        return self.rect.colliderect(ball.rect)