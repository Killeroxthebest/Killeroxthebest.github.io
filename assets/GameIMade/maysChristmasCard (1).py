# import turtle and random
import turtle
import random
import os
 #set window

wn = turtle.Screen()
wn.bgcolor("sky blue")

snowey = turtle.Turtle()
snowey.speed(100)

#define tree function
def Triangle(Tri):

    snowey.begin_fill()
    for i in range(1):
        for i in range(4):
          snowey.color("green")
          snowey.pencolor("green")
          snowey.fillcolor("green")
          snowey.forward(100)
          snowey.left(120)
        snowey.end_fill()    
# Tree sequence
snowey.teleport(0,-90)
Triangle(1)
snowey.teleport(100,-50)
Triangle(1)
snowey.teleport(50,75)
Triangle(1)

 # sequence for bark of tree

# 1. Set the fill color
snowey.fillcolor("brown")
snowey.pencolor("brown")
#snowey goto ts pos
snowey.teleport(80,-140)
# 2. Start the fill process
snowey.begin_fill()

# 3. Draw the shape with loops

for i in range(1):
   for i in range(4):
      snowey.left(90)
      snowey.forward(60)      
      
#for present sequence

# 4. End the fill process
snowey.end_fill()

# 1. Set the fill color
snowey.fillcolor("teal")
snowey.pencolor("teal")
#snowey goto ts pos
snowey.teleport(120,-140)
# 2. Start the fill process
snowey.begin_fill()

# 3. Draw the shape with loops

for i in range(1):
   for i in range(4):
      snowey.left(90)
      snowey.forward(50)      
      

# 4. End the fill process
snowey.end_fill()
############################# ORIENMENTS ################################################
# first orienment
#define circle function
def circle(color, x, y, radius):
    snowey.fillcolor(color)
    snowey.pencolor(color)
    snowey.begin_fill()
    snowey.teleport(x, y)
    snowey.circle(radius)
    snowey.end_fill()
circle("teal", 25, 0, 15)

# second
circle("coral", 75, -50, 15)

# third 
circle("yellow", 25, -100, 15)
############################### Snowman ###################################################

#Bottom snowman
circle("white", -150, -150, 45)
#Middle
circle("white", -150, -100, 35)
#Top
circle("white", -150, -50, 25)
############################### star ####################################
###################### source code that inspired this https://www.geeksforgeeks.org/python/python-draw-star-using-turtle-graphics/ ##############
for i in range(5):
   snowey.teleport(50,75)
   snowey.forward(50)
   snowey.right(144)
############################## a circle guy #################################
snowey.fillcolor("yellow")
snowey.pencolor("yellow")
snowey.begin_fill()
snowey.teleport(-300,-150)
snowey.circle(35)
snowey.end_fill()

############## eyes #################

snowey.fillcolor("black")
snowey.pencolor("Black")
snowey.begin_fill()
snowey.teleport(-275,-125)
snowey.circle(10)
snowey.end_fill()

snowey.fillcolor("black")
snowey.pencolor("Black")
snowey.begin_fill()
snowey.teleport(-325,-125)
snowey.circle(10)
snowey.end_fill()

######################### text guy ###############################
snowey.teleport(100,100)
snowey.write("I count as a item trust")

##################### image ##########################################
tr = turtle.Turtle()
wn = turtle.Screen()
image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "christmas-sukuna.gif")
wn.addshape(image_path)
tr.shape(image_path)
tr.teleport(-400,50)
wn = turtle.Screen()
wn.bgcolor("sky blue") 

################################ snow ##################################################
def snow(numberOflakes):
    
    snowflakes = []
    for i in range(10):
        snowey = turtle.Turtle()
        snowey.shape("turtle")
        snowey.color("white")
        snowey.speed(10)
        snowey.teleport(random.randint(-400,400),random.randint(-300,300))     #moves to random spot on screen
        snowey.shapesize(random.randint(1,3))     #stretches our shape
        snowflakes.append(snowey)

    while True:
        for s in snowflakes:
            #iterate throught the list
            speedX,speedY = random.randint(-20,20),random.randint(-5,35)
            s.rt(random.randint(0,90))  #makes the snow rotate
            newX = s.xcor()+speedX  #xcor( gets the x corrdinate
            newY = s.ycor()-speedY  #ycor() gets the y corrdinate

            #tell each flake to move
            s.teleport(newX,newY)

            #reset the snow if it hits the ground
            if s.ycor() < -375:
                s.color("red")
                s.stamp()
                s.penup()
                s.hideturtle()
                s.sety(550)   #sets the y value, but the pen is still down
                s.pendown
                s.color("white")
                s.showturtle()
                





snow(125)

wn.mainloop()