import turtle
import random
import time
# --- Configuration de la fenêtre ---
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)
turtle.colormode(255)

# --- Tortue d'affichage ---
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()
td=turtle.Turtle()




td.hideturtle()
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

def rectangle(l,h,x,y,couleur):
    td.up()
    td.goto(x,y)
    td.down()
    if couleur == "transparent":
        td.fillcolor("")
    else:
        td.fillcolor(couleur)
    td.begin_fill()
    for i in range (2):
        td.forward(l)
        td.left(90)
        td.forward(h)
        td.left(90)
    td.end_fill()



t.hideturtle()
t.speed(0)
t.penup()

def animation_matrix(memo = {}):

    if not memo:
        chars = "01abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{}|;:',.<>?/`~得于着下自之年过发后作里用道行所然家其些主样理心她本前开但因只从"
        num_cols = 60
        col_width = 25

        memo["chars"] = chars
        memo["num_cols"] = num_cols
        memo["cols_x"] = [-400 + i * col_width for i in range(num_cols)]
        memo["cols_y"] = [random.randint(-300, 230) for o in range(num_cols)]
        memo["trail_lengths"] = [random.randint(3, 12) for p in range(num_cols)]
        memo["speeds"] = [random.randint(5, 15) for m in range(num_cols)]

    t.clear()
    for i in range(memo["num_cols"]):
        # Faire tomber la colonne
        memo["cols_y"][i] -= memo["speeds"][i]
        
        # Si elle sort en bas, on la remet en haut
        if memo["cols_y"][i] < 100:
            memo["cols_y"][i] = random.randint(150, 230)
            memo["speeds"][i] = random.randint(5, 15)
            memo["trail_lengths"][i] = random.randint(6, 18)

        # DESSIN
        x = memo["cols_x"][i]
        y = memo["cols_y"][i]
        trail = memo["trail_lengths"][i]
        
        # on dessine seulement si c'est dans l'écran
        if -350 < y < 350 or -350 < y - (trail*20) < 350:
            for k in range(trail):
                yy = y - k * 20
                
                # couleurs
                if k == 0:
                    t.color(170, 255, 170)
                else:
                    fade = max(25, int(255 - (k/trail)*230))
                    t.color(0, fade, 0)
                
                t.goto(x, yy)
                # On écrit un caractère au hasard
                t.write(random.choice(memo["chars"]), font=("Courier", 12, "normal"))
    
    screen.update()
#rectangle(320,150,-160,-270)
#rectangle(340,170,-170,-280)
#grille(9,3, 5, -300, -100,"blue")
#grille(9,3, 5, 200, -100,"red")


def artifice_gagnant(x, y, couleur):
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(x, y)
    t.color(couleur, couleur, couleur)
    t.width(3)
    t.pendown()
    for i in range(1, 270, 30):
        t.color(abs(couleur -  3*i) % 255, abs(couleur - i) % 255, abs(couleur - 2*i) % 255)
        t.width(random.randint(1,5))
        t.forward(random.randint(50, 150))
        t.right(180)
        t.width(random.randint(1,5))
        t.forward(random.randint(50, 150))
        t.color(abs(couleur - 4*i) % 255, abs(couleur - 2*i) % 255, abs(couleur - 5*i) % 255)
        t.right(30)

def artifice_perdant(x, y, couleur):
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(x, y)
    t.color(couleur, couleur, couleur)
    t.width(3)
    t.pendown()
    for i in range(1, 270, 30):
        t.color(abs(couleur -  3*i) % 255, 0, 0)
        t.width(random.randint(1,5))
        t.forward(random.randint(50, 150))
        t.right(180)
        t.width(random.randint(1,5))
        t.forward(random.randint(50, 150))
        t.color(abs(couleur - 4*i) % 255, 0, 0)
        t.right(30)