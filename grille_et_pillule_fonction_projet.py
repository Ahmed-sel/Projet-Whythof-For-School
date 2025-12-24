import turtle 
from projet_textuelle_ylies_ahmed import nbAInit
from projet_textuelle_ylies_ahmed import nbBInit
td=turtle.Turtle()
screen = turtle.Screen()

screen.setup(width=800, height=600)


taille = 35
td.color("white")
td.speed(0)
td.width(2)
def carre(x, y):
    td.penup()
    td.goto(x, y)
    td.pendown()
    for _ in range(4):
        td.forward(taille)
        td.right(90)

        
def pillule(x,y,couleur):
    
    td.setheading(0)
    td.goto(x+19, y+8)
    td.pendown()
    td.fillcolor(couleur)
    td.begin_fill()
    td.circle(8, 180)
    td.forward(19)
    td.circle (8, 180)
    td.forward (19)
    td.end_fill()

def grille(N,cols, lignes, x, y,color):
    for col in range(cols):
        for ligne in range(lignes):
            bx = x + col * taille
            by = y - ligne * taille
            carre(bx, by)
            td.penup()
            cx = bx + taille / 4
            cy = by - taille
    pillule_A(N,x,y,color)

    
def pillule_A (N,x,y,couleur):
    for ligne in range(N//3+1):
        if ligne == N//3:
            ncols = N%3
        else:
            ncols = 3
        for col in range(ncols):
            bx = x + col * taille
            by = y - ligne * taille
            td.penup()
            cx = bx + taille / 4
            cy = by - taille 
            pillule(cx,cy,couleur)
        
def rectangle(l,h,x,y):
    td.up()
    td.goto(x,y)
    td.down()
    for i in range (2):
        td.forward(l)
        td.left(90)
        td.forward(h)
        td.left(90)

rectangle(320,150,-160,-270)
rectangle(340,170,-170,-280)
grille(9,3, 5, -300, -100,"blue")
grille(9,3, 5, 200, -100,"red")    







