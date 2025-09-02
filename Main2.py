import turtle

pen=turtle.Turtle()

#set pen size
pen.pensize(4)

#set pen colour
pen.pencolor("Yellow")
pen.fillcolor("Orange")

#drawing speed
pen.speed(5) 

#move pen to starting position
pen.penup()
pen.goto(0,0)
pen.down()

#begin filling
pen.begin_fill()

#draw a star
for _ in range(5):
    pen.forward(100)
    pen.right(144)
#end filling
pen.end_fill

#finish drawing
turtle.done()