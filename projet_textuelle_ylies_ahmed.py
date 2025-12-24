####################################
# jeu de Whythof avec règle
####################################

'''
Au départ, un nombre nbAInit d'objets de type A et
un nombre nbBInit d'objets de type B sont tirés au hasard.
Une liste regle contient la "règle du jeu" c'est à dire le nombre d'objets
qu'il est possible de retirer (e.g. regle=[2,3,5] signifie que l'on peut
retirer 2, 3 ou 5 objets). 
A chaque tour on doit retirer n objets où n est dans regle de la façon suivante:
    retirer n objets dans A 
    ou bien
    retirer n objets dans B
    ou bien
    retirer n objets à la fois dans A et B
'''

'''La structure proposée ci-dessous est le minimum pour décomposer le code.
N'hésitez pas à ajouter des fonctions/procédures qui vous paraissent utiles
pour améliorer la décomposition et le lisibilité du code.
'''

# pour pouvoir faire joueur l'ordinateur
import random
import turtle
import time
from matrixcode_rain import pillule_A, rectangle, grille, pillule, animation_matrix , artifice_gagnant, artifice_perdant

# affiche les objets "A" ou "B", - si l'objet a été enlevé
# nbA est le nombre de A actuel, nbAInit est le nombre de A initial
# nbB est le nombre de B actuel, nbBInit est le nombre de B initial
def afficheObjets(nbA, nbAInit, nbB, nbBInit):
    ligneA = "A : " + nbA*"A" + (nbAInit-nbA)*"-"
    ligneB = "B : " + nbB*"B" + (nbBInit-nbB)*"-"
    print(ligneA)
    print(ligneB)

# renvoie vrai si on peut jouer dans A ou dans B
def peutJouer(nbA,nbB,regle) :
    for i in regle:
        if nbA >= i or nbB >= i:
            return True
    return False     


# fait jouer le joueur
# renvoie un couple (cA,cB) où cA est le nombre choisi pour retirer dans A
# et cB est le nombre choisi pour retirer dans B
def joueurJoue(nbA, nbB, regle):
    #on commence par demander le nombre de A et de B à retirer 
    cA = int(turtle.numinput("Votre choix","Combien de A ?",minval=0,maxval=nbA))
    cB = int(turtle.numinput("Votre choix","Combien de B ?",minval=0,maxval=nbB))
    while (
        # On a pas le droits de prendre (0,0)
        (cA == 0 and cB == 0)
        or
        # Si cA>0, il doit être dans la règle ; si cA=0 c’est autorisé
        ((cA != 0 and cA not in regle) or (cB != 0 and cB not in regle))
        or
        # On regarde si le nombre choisi n'est pas supérieur au nombre qu'il y a 
        (cA > nbA or cB > nbB)
        or
        # si on prend A et B , ils doivent être égaux
        (cA != 0 and cB != 0 and cA != cB)
    ):

        
        if cA == 0 and cB == 0:
            print("Impossible de ne pas sélectionner d'objet")

        elif (cA != 0 and cA not in regle) or (cB != 0 and cB not in regle):
            print("Vos nombres ne sont pas dans la règle")
        elif cA > nbA or cB > nbB:
            print("Impossible, il n'a que", nbA, "A restants et", nbB, "B restants")

        elif cA != 0 and cB != 0 and cA != cB:
            print("!!! Si vous prenez des A ET des B il faut en prendre autant")

        #on redemande de choisir pour qu'il corrige 
        cA = int(turtle.numinput("Votre choix","Combien de A ?",minval=0,maxval=nbA))
        cB = int(turtle.numinput("Votre choix","Combien de B ?",minval=0,maxval=nbB))

    # le couple est correct
    return (cA, cB)
           
# fait jouer l'ordinateur
# renvoie un couple (cA,cB) où cA est le nombre choisi pour retirer dans A
# et cB est le nombre choisi pour retirer dans B
def ordiJoue(nbA,nbB,regle):
    print("L'ordi réflechi",end="")
    for _ in range(100):
        print(".",end="")
    print()
    # Indique si A et B sont jouables (assez d'objets pour retirer regle[0])
    Ap = True
    Bp = True
    if nbA < regle[0]:
        Ap = False
    if nbB < regle[0]:
        Bp = False
    # Cas ou l'ordinateur décide d'essayer de jouer dans A et B en même temps
    if random.randint(0,1)==1 and Bp and Ap:
        possib = []
        for i in regle:
            if i <= nbA and i <= nbB:
                possib.append(i)

        cA = random.choice(possib)
        cB = cA
        print("L'ordinateur a choisi de retirer" ,cA," dans A et dans B")
    else:
        # Cas ou seule B est jouable
        if Bp and not(Ap):
            possib = []
            for i in regle:
                if i <= nbB:
                    possib.append(i)
            cB = random.choice(possib)
            cA = 0
            print("L'ordinateur a choisi de retirer",cB," dans B")
        # Cas ou seule A est jouable
        elif Ap and not Bp:
            possib = []
            for i in regle:
                if i <= nbA:
                    possib.append(i)
            cA = random.choice(possib)
            cB = 0
            print("L'ordinateur a choisi de retirer",cA," dans A")
        # Cas ou les deux sont possibles, mais l'ordi choisit A
        elif random.randint(0,1)==1:
            possib = []
            for i in regle:
                if i <= nbA:
                    possib.append(i)
            cA = random.choice(possib)
            cB = 0
            print("L'ordinateur a choisi de retirer",cA, "dans A")
        # Cas ou l'ordi choisit B
        else:
            possib = []
            for i in regle:
                if i <= nbB:
                    possib.append(i)
            cB = random.choice(possib)
            cA = 0
            print("L'ordinateur a choisi de retirer",cB, "dans B")
    return (cA,cB)
    
    # utilise random.choice(regle) pour choisir que retirer
    # Par exemple, random.choice([1,2,3,12]) renvoie un nombre parmi 1,2,3 et 12
    # utilise random.randint(0,1) pour décider si l'ordi prend dans A ou dans B ou dans les deux

# --- Initialisation du jeu ---
ttexte = turtle.Turtle()
ttexte.hideturtle()
nbAInit = random.randint(5,15)
nbBInit = random.randint(5,15)

rectangle(320,150,-160,-270,"#041B03")
rectangle(340,170,-170,-280,"transparent")
grille(nbAInit,3, 5, -300, -100,"#2020E7")
grille(nbBInit,3, 5, 200, -100,"#F54646") 


turtle.title("Bienvenue dans le jeu de Whythof")
# Définition des règles possibles pour le nombre d'objets retirables
regles_possibles = [
    [1,2,3],
    [2,3,5],
    [1,4,6],
    [3,7,9],
]
ttexte.penup()
ttexte.color("#5F8C70")
ttexte.width(4)
rectangle(800,150,-400,230,"#041B03")
ttexte.goto(0,240)
ttexte.write("JEU DE WHYTHOF", align="center", font=("Miltown", 36, "normal"))
regle = random.choice(regles_possibles)
ttexte.goto(0,-240)
ttexte.write(str(regle),align="center", font=("Bar-Code 39 lesbar", 45, "normal"))
regle.sort()
# Initialisation des nombres d'objets actuels
nbA = nbAInit
nbB = nbBInit
# Indicateur de fin de partie
partieFinie = False

# Boucle principale du jeu (tant qu'un coup est possible et que la partie n'est pas finie)
while peutJouer(nbA, nbB, regle) and not partieFinie:
    for i in range(30):
        animation_matrix()  
        time.sleep(0.01)
    # Affichage de l'état actuel des objets
    afficheObjets(nbA, nbAInit, nbB, nbBInit)
    # Coup du joueur récupéré via la fonction joueurJoue
    (cA, cB) = joueurJoue(nbA, nbB, regle)
    nbA -= cA  # Mise à jour du nombre d'objets actuels A après le coup du joueur
    nbB -= cB  # Mise à jour du nombre d'objets actuels B après le coup du joueur
    if nbA != nbAInit or nbB != nbBInit:
        turtle.clear()
        grille(nbA,3, 5, -300, -100,"#2020E7")
        grille(nbB,3, 5, 200, -100,"#F54646")
    # Vérification si le joueur a gagné (plus de coup possible après son tour)
    if not peutJouer(nbA, nbB, regle):
        print("BRAVO ! Vous avez gagné !")
        ttexte.penup()
        ttexte.hideturtle()
        rectangle(800,600,-400,-300,"#000000")
        for i in range(20):
            artifice_gagnant(random.randint(-400,400),random.randint(-300,300),random.randint(1,255))
        rectangle(800,200,-400,-100,"#FAFA4A")
        ttexte.goto(0,0)
        ttexte.write("BRAVO !",align="center", font=("Miltown", 20, "bold"))
        ttexte.goto(0,-40)
        ttexte.write("VOUS AVEZ GAGNÉ !",align="center", font=("Miltown", 20, "normal"))
        turtle.update()
        time.sleep(5)
        partieFinie = True
        
    else:
        # Début du tour de l'ordinateur
        afficheObjets(nbA, nbAInit, nbB, nbBInit)
        # Récupération du coup de l'ordinateur
        (cA, cB) = ordiJoue(nbA, nbB, regle)

        nbA -= cA  # Mise à jour du nombre d'objets actuels A après le coup de l'ordinateur
        nbB -= cB  # Mise à jour du nombre d'objets actuels B après le coup de l'ordinateur

        # Vérification si l'ordinateur a gagné (plus de coup possible après son tour)
        if not peutJouer(nbA, nbB, regle):
            print("PERDU ! L'ordinateur a gagné !")
            ttexte.penup()
            ttexte.hideturtle()
            rectangle(800,600,-400,-300,"#000000")
            for i in range(20):
                artifice_perdant(random.randint(-400,400),random.randint(-300,300),random.randint(1,255))
            rectangle(800,200,-400,-100,"#7F1919")
            ttexte.goto(0,0)
            ttexte.write("PERDU !", align="center", font=("Miltown", 20, "bold"))
            ttexte.goto(0,-40)
            ttexte.write("L'ORDINATEUR A GAGNÉ !", align="center", font=("Miltown", 20, "normal"))
            turtle.update()
            time.sleep(5)
            partieFinie = True
            
# Fin de la boucle principale du jeu
