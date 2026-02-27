import turtle
import player as pl
import objects as ob

#setup
wn = turtle.Screen()
counter_interval = 100 #every 1000 is a second
ob.square_wall(100,0,-300)

#functions
def turn():
    print("yo")
    pl.turn()
    wn.ontimer(turn, counter_interval) 

wn.onkeypress(pl.left, "a")
wn.onkeypress(pl.right, "d")
wn.onkeypress(pl.up, "w")

wn.listen()
wn.ontimer(turn, counter_interval) 
wn.mainloop()