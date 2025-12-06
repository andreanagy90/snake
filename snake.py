import pygame, sys, os, random
from pygame.math import Vector2
#Create game

pygame.init()
pygame.mixer.init()



# Script libary main path
BASE_PATH =getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

""" def text_path (filename):
    return os.path.join(BASE_DIR, filename)
 """
highscore = os.path.join(BASE_PATH,"highscore.txt")

if not os.path.exists(highscore):
    with open(highscore, "w") as f:
        f.write("0\n")


font = pygame.font.SysFont(["consolas", "couriernew", "monospace"], 20)
score_font = pygame.font.SysFont(["consolas", "couriernew", "monospace"], 15)
pause = pygame.font.SysFont(["consolas", "couriernew", "monospace"], 30)
retro_font = pygame.font.SysFont(["consolas", "couriernew", "monospace"], 80, bold=True)


# Variables (color, sizes, etc)
LIGHT_C = (65, 184, 51)
DARK_C = (51, 30, 47)
PAUSE_C = (8, 41, 5)

cellas_size = 25
number_cellas = 25
OFFSET = 30


# create food class
class Food:
    def __init__(self, snake_body):
        self.position = self.random_position(snake_body)
        img_path = os.path.join(BASE_PATH, "apple_1.png")
        original_image = pygame.image.load(img_path).convert_alpha()
        self.image = pygame.transform.scale(original_image, (cellas_size, cellas_size))
# Drawing 

    def draw(self):
        food_rect = pygame.Rect(OFFSET + self.position.x * cellas_size, OFFSET + self.position.y * cellas_size, cellas_size, cellas_size)
#        pygame.draw.rect(screen, DARK_C, food_rect)
        screen.blit(self.image, food_rect)

#Create random position and random food

    def random_cellas(self):
        x = random.randint(0, number_cellas-1)
        y = random.randint(0, number_cellas-1)
        return Vector2(x, y)


    def random_position(self, snake_body):
        """ x = random.randint(0, number_cellas -1)
        y = random.randint(0, number_cellas -1) """
        position = self.random_cellas()

        while position in snake_body:
            position = self.random_cellas()
        
        return position
# Create snake and behaviors
class Snake:
    def __init__(self):
        self.body = [Vector2(6, 9), Vector2(5, 9), Vector2(4, 9)]
        self.direction = Vector2 (1, 0)
        self.add_segment = False
        self.eat_sound = pygame.mixer.Sound(os.path.join(BASE_PATH,"sounds","eat.mp3"))
        self.gameover_sound = pygame.mixer.Sound(os.path.join(BASE_PATH,"sounds","game_over.mp3"))
        self.win_sound = pygame.mixer.Sound(os.path.join(BASE_PATH,"sounds","win.mp3"))

    
    def draw(self):
        for segment in self.body:
            segment_rect = (OFFSET + segment.x * cellas_size, OFFSET + segment.y * cellas_size, cellas_size, cellas_size)
            pygame.draw.rect(screen, DARK_C, segment_rect, 0, 7)

#This is update snake's body

    def update(self):
        self.body.insert(0, self.body[0]+ self.direction)
        
        if self.add_segment == True:
            self.add_segment = False


        else:
            self.body = self.body[:-1]

    def reset(self):
        self.body = [Vector2(6, 9), Vector2(5, 9), Vector2(4, 9)]
        self.direction = Vector2 (1, 0)
        self.add_segment = False


            


# Create game

class Game:
    global highscore
    def __init__(self):
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.state = "START"
        self.score = 0
        self.snake_speed = 220
        with open (highscore, "r+") as file:
            line = file.readline().strip()
            self.highscore = int(line)
            if line.isdigit():
                pass
            else:
                file.write("0\n")
        self.has_played_win_sound = False
            

                
        

                            

    def draw (self):
        self.food.draw()
        self.snake.draw()

    def update(self):
        if self.state == "RUNNING":
            self.snake.update()
            self.check_food()
            self.check_edges()
            self.check_tail()
            self.check_level()
            self.highs_score_save()


    
    def check_food(self):
        if self.snake.body[0] == self.food.position:
            self.food.position = self.food.random_position(self.snake.body)
            self.snake.add_segment = True
            self.score += 1
            self.snake.eat_sound.play()

    def check_edges (self):
        if self.snake.body[0].x == number_cellas or self.snake.body [0].x == -1:
            self.game_over()
        if self.snake.body[0].y == number_cellas or self.snake.body [0].y == -1:
            self.game_over()

    def game_over(self):
        self.highs_score_save()
        self.snake.reset()
        self.food.position = self.food.random_position(self.snake.body)
        self.state = "STOPPED"
        self.score = 0
        self.snake.gameover_sound.play()
        self.snake_speed = 220
        pygame.time.set_timer(SNAKE_UPDATE, self.snake_speed)
        self.has_played_win_sound = False

    def start(self):
        self.state("START")
        self.highs_score_save()
        self.score = 0


    def check_tail(self):
        head_body = self.snake.body[1:]
        if self.snake.body[0] in head_body:
            self.game_over()

    def pause (self):
        self.state = "PAUSED"

    def check_level(self):
        levels = (15, 30, 45, 60, 75, 90 )
        if self.score in levels:
            self.level_up()

    def level_up(self):
        if self.snake_speed > 50:
            self.snake_speed = int(self.snake_speed*0.995)
            pygame.time.set_timer(SNAKE_UPDATE, self.snake_speed)

    def highs_score_save(self):
        if self.score >= int(self.highscore):
            self.highscore = int(self.score)
            with open (highscore, 'w') as file:
                file.write (f"{self.highscore}\n")
            """ if self.score == int(self.highscore):
                self.snake.win_sound.play()
         """
            if not self.has_played_win_sound:
                self.snake.win_sound.play()
                self.has_played_win_sound = True

#Display 
screen = pygame.display.set_mode((2*OFFSET + cellas_size*number_cellas, 2* OFFSET + cellas_size*number_cellas))

pygame.display.set_caption("Retro snake - Andika®")

clock = pygame.time.Clock()


#food = Food()
#snake = Snake()
game = Game()


SNAKE_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SNAKE_UPDATE, 200)

#food_surface = pygame.image.load("/home/lovequinn/Asztal/snake/pngegg.png")

while True:
    for event in pygame.event.get():
        if event.type == SNAKE_UPDATE:
            game.update()

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if game.state == "STOPPED":
                game.state = "RUNNING"
            if game.state == "PAUSED":
                game.state = "RUNNING"
            if game.state == "START":
                game.state = "RUNNING"
            if event.key == pygame.K_UP and game.snake.direction != Vector2(0, 1):
                game.snake.direction = Vector2 (0, -1)
            if event.key == pygame.K_DOWN and game.snake.direction != Vector2(0, -1):
                game.snake.direction = Vector2 (0, 1)
            if event.key == pygame.K_RIGHT and game.snake.direction != Vector2(-1, 0):
                game.snake.direction = Vector2 (1, 0)
            if event.key == pygame.K_LEFT and game.snake.direction != Vector2(1, 0):
               game.snake.direction = Vector2 (-1, 0)
            if event.key == pygame.K_p:
                game.pause()



    screen.fill(LIGHT_C)
    pygame.draw.rect(screen, DARK_C, (OFFSET-5, OFFSET-5,cellas_size*number_cellas+10, cellas_size*number_cellas+10), 5)

    """ food.draw()
    snake.draw() """
    
    if game.state in ("RUNNING", "PAUSED"):
        game.draw()
    title_surface = font.render("ReTrO SnAkE", True, DARK_C)
    score_surface = score_font.render(f"Score: {game.score}", True, DARK_C)
    paused_surface = pause.render("Press Any key to continue", True, PAUSE_C)
    highscore_surface = score_font.render (f"Highscore: {game.highscore}", True, DARK_C)
    pause_text_surface = score_font.render ("Press -p- for Pause", True, DARK_C)
    start_surface = retro_font.render("-START-", True, PAUSE_C)
    start_surface_02 = font.render("Press a key", True, PAUSE_C)

    screen.blit(title_surface, (OFFSET +250, 5))
    screen.blit(score_surface, (OFFSET +550, 8))
    screen.blit(highscore_surface,(OFFSET +5, 8))
    screen.blit(pause_text_surface, (OFFSET +220, 665))
    
    if game.state == "PAUSED":
        screen.blit(paused_surface, (OFFSET +90,220))
    if game.state == "START":
        screen.blit(start_surface,(180,250))
        screen.blit(start_surface_02, (285,400))


    pygame.display.update()
    clock.tick(60)


