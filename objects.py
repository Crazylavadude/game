import turtle

wn = turtle.Screen()
walls = []

def square_wall(length, x, y):
    new_turtle = turtle.Turtle()
    new_turtle.speed(0)
    new_turtle.up()
    new_turtle.goto(-length/2, -length/2)
    new_turtle.begin_poly()
    for step in range(4):
        new_turtle.forward(length)
        new_turtle.left(90)
    new_turtle.end_poly()
    wn.register_shape("SQUARE", new_turtle.get_poly())
    new_turtle.shape("SQUARE")
    walls.append(new_turtle)
    new_turtle.goto(x,y)
    