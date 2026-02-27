import turtle

character = turtle.Turtle()
character.up()
next_x = character.xcor()
next_y = character.ycor()

def turn():
    global next_x, next_y
    next_y = next_y - 30
    character.goto(next_x, next_y)
    next_x = character.xcor()
    next_y = character.ycor()

def up():
    global next_y
    next_y = next_y + 60

def right():
    global next_x
    next_x = next_x + 30

def left():
    global next_x
    next_x = next_x - 30