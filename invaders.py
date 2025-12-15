import random
from turtle import Turtle, Screen
import time

color = ['violet', 'indigo', 'blue','green', 'yellow', 'orange', 'red']

screen = Screen()
screen.bgcolor("white")
screen.bgpic("zaaloot.gif")
screen.setup(width=800, height=600)
screen.title("Mina Space Invaders")
screen.tracer(0)

########## creat brick################
brick_y = 0 
brick_x = -330
bricks = []
layer = []

def creat_break(brick_x, brick_y):
    global brick
    brick = Turtle()
    brick.color(random.choice(color))
    brick.shape("turtle")
    brick.shapesize(stretch_wid=3, stretch_len=1)
    brick.setheading(270)
    brick.penup()
    brick.goto(brick_x,brick_y)
    layer.append(brick)

def rows(brick_x, brick_y):
    for _ in range(0,11):
        creat_break(brick_x, brick_y)
        brick_x += 65

def columns(brick_x, brick_y):
    for _ in range(0, 11):
        rows(brick_x, brick_y)
        brick_y += 25

columns(brick_x, brick_y)

########create paddle ###############

paddle = Turtle()
paddle.shape("square")
paddle.color("black")
paddle.shapesize(stretch_wid=7, stretch_len=1)
paddle.penup()
paddle.setheading(90)
paddle.goto(0, -260)


def move_left():
    global paddle
    new_x = paddle.xcor() - 10
    paddle.goto( new_x, -260)


def move_right():
    global paddle
    new_x = paddle.xcor() + 10
    paddle.goto( new_x, -260)


###########Enenmy Bullets###############
global bullet
bullet = Turtle()
bullet.color("red")
bullet.setheading(270)
bullet.penup()
bullet.goto(0, 0)
    

def move_bullets():
    global bullet
    bullet.goto(bullet.xcor(),  bullet.ycor()-10)
    if bullet.ycor() < -270 :
        bullet.hideturtle()
        bullet.goto(random.randint(-370,370), random.randint(0, 260))
        bullet.showturtle()


######### balls ##################
ball = Turtle()
ball.color("blue")
ball.shape("arrow")
ball.shapesize(stretch_wid=1, stretch_len=1)
ball.penup()
ball.setheading(90)
ball.goto(0, 0)
ball_x = 10
ball_y = 10


def ball_move(ball_x = 10, ball_y = 20 ):
    global ball
    n_x = paddle.xcor() + ball_x
    n_y = ball.ycor() + ball_y
    ball.goto(n_x, n_y)


screen.listen()
screen.onkeypress(move_left,"Left")
screen.onkeypress(move_right,"Right")


is_on = True
while is_on :
     screen.update()
     time.sleep(0.07)
     for brick in layer:
         if ball.distance(brick) < 30 and ball.ycor() < brick.ycor() + 20 or ball.xcor() > 370 or ball.xcor() < -370 or ball.ycor() > 270 :
            #  ball_x *= 1
            #  ball_y *= -1
             brick.hideturtle()
             layer.pop(layer.index(brick))
             ball.hideturtle()
             ball.goto(paddle.xcor(), paddle.ycor())
             ball.showturtle()
     if bullet.distance(paddle) < 30 :
         paddle.goto(0, -120)
         paddle.hideturtle()
         bullet.hideturtle()
         paddle.write("Game Over", align="center", font=("Arial", 80, "normal"))
         is_on = False 

     elif bullet.distance(ball) < 30:
             ball.hideturtle()
             ball.goto(paddle.xcor(), paddle.ycor())
             ball.showturtle()
             bullet.hideturtle()
             bullet.goto(0, 0)
             bullet.showturtle()

     elif len(layer) == 0:
         paddle.goto(0, -120)
         paddle.write("Game Over, Winner", align="center", font=("Arial", 80, "normal"))
         is_on = False

     ball_move(ball_x, ball_y)
    #  create_bullet()
     move_bullets()



screen.exitonclick()