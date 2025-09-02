import turtle

#set up the pen
pen=turtle.Turtle()

#set pen size
pen.pensize(4)

#set pen colour
pen.pencolor("Blue")

#drawing speed
pen.speed(5) 

#move pen to starting position
pen.penup()
pen.goto(70,-70)
pen.down()

#draw the polygon
angle=360/10
for _ in range(10):
    pen.forward(50)
    #turn prn according to angle
    pen.left(angle)

#stop drawing
turtle.done()