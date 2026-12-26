import random, pgzrun

WIDTH = 400
HEIGHT = 400
TITLE = "Snowman Gift Collector"

snowman = Actor("snowman")
snowman.pos = 100, 100

gift = Actor("gift")
gift.pos = 200, 200

tryagain = Actor("tryagain")
tryagain.pos = 200, 250

score = 0
game_over = False

def draw():
    screen.clear()
    screen.blit("winter", (0, 0))
    snowman.draw()
    gift.draw()
    screen.draw.text("Score: {}".format(score), center=(200, 20))
    if game_over:
        screen.fill("blue")
        tryagain.draw()
        screen.draw.text("Time's up! Your score is: {}".format(score), center=(200, 200))

def move_gift():
    gift.x = random.randint(50, 350)
    gift.y = random.randint(50, 350)

move_gift()

def update():
    global score

    if keyboard.right:
        snowman.x = snowman.x + 2

    if keyboard.left:
        snowman.x = snowman.x - 2

    if keyboard.up:
        snowman.y = snowman.y - 2

    if keyboard.down:
        snowman.y = snowman.y + 2

    if snowman.colliderect(gift):
        move_gift()
        score = score + 10

def timer():
    global game_over
    game_over = True

clock.schedule(timer, 60.0)

def on_mouse_down(pos):
    global game_over, score
    if tryagain.collidepoint(pos):
        game_over = False
        score = 0
        clock.schedule(timer, 60.0)

pgzrun.go()