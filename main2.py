import random, pgzrun

WIDTH = 400
HEIGHT = 400
TITLE = "Bee game"

bee=Actor("bee")
bee.pos=100,100

flower=Actor("flower")
flower.pos=200,200

tryagain=Actor("tryagain")
tryagain.pos=200,250
score=0
game_over=False

def draw () :
    screen.blit("grass", (0,0))
    bee.draw()
    flower.draw()
    screen.draw.text("Score: {}".format(score), center = (200,20))
    if game_over :
        screen.fill("red")
        tryagain.draw()
        screen.draw.text("Time's up! Your score is: {}".format(score), center = (200,200))

def move_flower () :
    flower.x = random.randint(50,350)
    flower.y = random.randint(50,350)

move_flower()

def update () :
    global score 

    if keyboard.right:
        bee.x=bee.x+2

    if keyboard.left:
        bee.x=bee.x-2

    if keyboard.up:
        bee.y=bee.y-2

    if keyboard.down:
        bee.y=bee.y+2

    if bee.colliderect(flower):
        move_flower()
        score = score+10

def timer () :
    global game_over
    game_over = True

clock.schedule(timer, 60.0)

def on_mouse_down (pos) :
    global game_over, score
    if tryagain.collidepoint(pos) :
        game_over = False
        score = 0

pgzrun.go()