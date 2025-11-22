from pygame import *

WIDTH, HEIGHT = 1400, 760

class Mine:
    def __init__(self, x, y, radius = 12, color = (255,0,0)):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color

        self.rect = Rect(x - radius, y - radius, radius * 2, radius * 2)

    def draw(self, surface):
        draw.circle(surface, self.color, (self.x, self.y), self.radius)
        draw.line(surface, (10,10,10), (self.x-5, self.y-5), (self.x+5, self.y+5), 2)
        draw.line(surface, (10,10,10), (self.x+5, self.y-5), (self.x-5, self.y+5), 2)

    def stolk(self, ball):
        return self.rect.colliderect(ball.rect)