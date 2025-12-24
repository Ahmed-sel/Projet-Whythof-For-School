from turtle import *
def rectangle(l,h,x,y):
    goto(x,y)
    for i in range (2):
        forward(l)
        left(90)
        forward(h)
        left(90)


def mains (l,x,y):
    for i in range (4):
        x += l/5 * i
        y -= l/5 * i
        goto(x,y)
        h  = 210 + (l/5 * i)
        setheading(h)
        forward (l)
        circle(20,extent = 180)
        forward (l)
    right(20)
    forward(50)
    circle (100, 195, steps = 10)
    right(70)
    forward(70)
    circle(20,180)
    forward(50)

        
def pillule(x,y,couleur):
    
    setheading(0)
    goto(x+19, y+8)
    pendown()
    fillcolor(couleur)
    begin_fill()
    circle(8, 180)
    forward(19)
    circle (8, 180)
    forward (19)
    end_fill()

mains(70,0,0)
