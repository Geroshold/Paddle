from pygame import *
from Racket import Paddle
from random import randint
from Ball import Ball
from Mines import Mine

WIDTH, HEIGHT = 1400, 760
FPS = 60

class Game:
    def __init__(self):
        init()

        display.set_caption("Two-players Paddle")
        self.screen = display.set_mode([WIDTH, HEIGHT])
        self.clock = time.Clock()
        self.running = True
        self.count = 0

        self.player1 = Paddle(20, 370, 10, 100, (0, 0, 255))
        self.player2 = Paddle(1370, 370, 10, 100, (0, 0, 255))
        self.ball = Ball(WIDTH//2, HEIGHT//2, 10, (0,255,0))

        self.player_score = 0
        self.enemy_score = 0
        font.init()
        self.score_font = font.Font(None, 36)

        self.mines = []

    def events(self):
        for e in event.get():
            if e.type == QUIT:
                self.running = False
            if e.type == KEYDOWN:
                if e.key == K_q:
                    self.running = False

    def update(self):
        keys = key.get_pressed()
        self.player1.movement(keys, K_w, K_s)  # W/S для игрока
        self.player2.movement(keys, K_i, K_k)

        self.ball.movement()

        if self.player1.stolk(self.ball) or self.player2.stolk(self.ball):
            if self.count == 7:
                self.mines.pop(0)
                self.mines.append(Mine(randint(WIDTH//2 - 300, WIDTH//2 + 300), randint(HEIGHT//2-200, HEIGHT//2+200)))
            else:
                self.mines.append(Mine(randint(WIDTH//2 - 300, WIDTH//2 + 300), randint(HEIGHT//2-200, HEIGHT//2+200)))
                self.count += 1
            self.ball.speed_x *= -1
            self.ball.speed_x *= 1.05
            self.ball.speed_y *= 1.05

        self.check_mine_collisions()

        if self.ball.rect.left <= 0:
            self.enemy_score += 1
            self.ball.reset()
            self.mines = []
            self.count = 0
        elif self.ball.rect.right >= WIDTH:
            self.player_score += 1
            self.ball.reset()
            self.mines = []
            self.count = 0

    def check_mine_collisions(self):
        for mine in self.mines:
            if mine.stolk(self.ball):
                if self.ball.speed_x > 0:
                    self.enemy_score += 1
                else:
                    self.player_score += 1

                self.ball.reset()
                self.mines = []
                self.count = 0

    def draw(self):
        self.screen.fill((0, 0, 0))

        for y in range(10, HEIGHT - 10, 30):
            draw.rect(self.screen, (255, 255, 255), (WIDTH // 2, y, 4, 15))
        draw.line(self.screen, (255, 255, 255), (60, HEIGHT - 10), (WIDTH - 60, HEIGHT - 10), 5)
        draw.line(self.screen, (255, 255, 255), (60, 10), (WIDTH - 60, 10), 5)

        self.player1.draw(self.screen)
        self.player2.draw(self.screen)
        self.ball.draw(self.screen)

        for mine in self.mines:
            mine.draw(self.screen)

        player_text = self.score_font.render(str(self.player_score), True, (0, 0, 255))
        enemy_text = self.score_font.render(str(self.enemy_score), True, (0, 0, 255))
        self.screen.blit(player_text, (WIDTH // 4, 20))
        self.screen.blit(enemy_text, (3 * WIDTH // 4, 20))

        display.flip()

    def show_final_score(self):
        self.screen.fill((0, 0, 0))
        final_text = self.score_font.render(f"ФИНАЛЬНЫЙ СЧЕТ", True, (0, 0, 255))
        player_final = self.score_font.render(f"Игрок 1: {self.player_score}", True, (0, 0, 255))
        enemy_final = self.score_font.render(f"Игрок 2: {self.enemy_score}", True, (0, 0, 255))
        exit_text = self.score_font.render("Нажмите любую клавишу для выхода", True, (0, 0, 255))

        self.screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, HEIGHT // 2 - 60))
        self.screen.blit(player_final, (WIDTH // 2 - player_final.get_width() // 2, HEIGHT // 2 - 20))
        self.screen.blit(enemy_final, (WIDTH // 2 - enemy_final.get_width() // 2, HEIGHT // 2 + 20))
        self.screen.blit(exit_text, (WIDTH // 2 - exit_text.get_width() // 2, HEIGHT // 2 + 80))

        display.flip()

        waiting = True
        while waiting:
            for e in event.get():
                if e.type == QUIT or e.type == KEYDOWN:
                    waiting = False
    def run(self):
        while self.running:
            self.events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        self.show_final_score()
        quit()

game = Game()
game.run()

quit()