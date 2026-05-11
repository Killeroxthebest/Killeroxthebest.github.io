# import turtle and random
import turtle
import random
import os
 #set window

wn = turtle.Screen()
wn.bgcolor("sky blue")

snowey = turtle.Turtle()
snowey.speed(100)
# define circle function
def circle(color, x, y, radius):
    snowey.fillcolor(color)
    snowey.pencolor(color)
    snowey.begin_fill()
    snowey.teleport(x, y)
    snowey.circle(radius)
    snowey.end_fill()
circle("coral", 75, -50, 15)

turtle.mainloop()