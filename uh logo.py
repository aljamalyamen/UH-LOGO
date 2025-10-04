import os
os.system('cls')
import turtle

wn = turtle.Screen()
alex=turtle.Turtle()
tess=turtle.Turtle()
wn.bgcolor("red")
alex.color("white")
alex.pensize(10)

tess.color("white")
tess.pensize(10)


alex.right(180)
alex.forward(10)
alex.right(45)
alex.forward(20)
alex.right(45)
alex.forward(50)
alex.right(180)
alex.forward(50)
alex.left(45)
alex.forward(20)
alex.left(45)
alex.forward(20)
alex.left(45)
alex.forward(20)
alex.left(45)
alex.forward(50)


tess.left(90)
tess.forward(25)
tess.left(180)
tess.forward(75)
tess.left(180)
tess.forward(35)
tess.right(90)
tess.forward(40)
tess.left(90)
tess.forward(40)
tess.left(180)
tess.forward(75)

wn.exitonclick()