"""Estelle Doriot
Paysage urbain
Dessin d'un paysage urbain nocturne avec la bibliothèque turtle
"""

from random import randint
import turtle


def rectangle(
    x: int,
    y: int,
    largeur: int,
    hauteur: int,
    couleur: tuple[float, float, float],
) -> None:
    """dessine un rectangle

    Args:
        x (int): abscisse du coin en bas à gauche
        y (int): ordonnée du coin en bas à gauche
        largeur (int): largeur du rectangle
        hauteur (int): hauteur du rectangle
        couleur (tuple[float, float, float]): couleur du rectangle en RGB (couleurs entre 0 et 1)
    """
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.fillcolor(couleur)
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(largeur)
        turtle.left(90)
        turtle.forward(hauteur)
        turtle.left(90)
    turtle.end_fill()


def coord_1(x: int, y: int, largeur: int) -> tuple[int, int, int]:
    """calcule le nombre de fenêtres par étage et les coordonnées du coin en bas à gauche de la première fenêtre

    Args:
        x (int): abscisse du coin en bas à gauche de l'immeuble
        y (int): ordonnée du coin en bas à gauche de l'immeuble
        largeur (int): largeur de l'immeuble

    Returns:
        tuple[int, int, int]: nombre de fenêtres par étage, abscisse et ordonnée du coin en bas à gauche de la première fenêtre
    """
    n = (largeur - 10) // 24
    x1 = x + (largeur - (n * 24 - 10)) // 2
    y1 = y + 70
    return n, x1, y1


def building(
    x: int,
    y: int,
    largeur: int,
    hauteur: int,
    couleur: tuple[float, float, float],
) -> None:
    """dessine un immeuble avec une porte

    Args:
        x (int): abscisse du coin en bas à gauche
        y (int): ordonnée du coin en bas à gauche
        largeur (int): largeur du rectangle
        hauteur (int): hauteur du rectangle
        couleur (tuple[float, float, float]): couleur du rectangle en RGB (couleurs entre 0 et 1)
    """
    # immeuble
    rectangle(x, y, largeur, hauteur, couleur)
    # porte
    rectangle(x + largeur // 2 - 10, y, 20, 40, (0, 0, 0))
    # fenêtres
    n, x1, y1 = coord_1(x, y, largeur)
    for i in range((hauteur - 70) // 24):
        for j in range(n):
            rectangle(x1 + j * 24, y1 + i * 24, 14, 14, (0, 0, 0))


def cercle(x: int, y: int, taille: int, couleur: str | tuple) -> None:
    """dessine un cercle

    Args:
        x (int): abscisse du début du cercle
        y (int): ordonnée du début du cercle
        taille (int): taille du cercle
        couleur (str | tuple): couleur de remplissage du cercle
    """
    turtle.goto(x, y)
    turtle.begin_fill()
    turtle.color(couleur)
    turtle.circle(taille)
    turtle.end_fill()


def fond():
    """ajoute une couleur de fond et dessine la lune"""
    couleur_fond = (20, 21, 30)
    turtle.bgcolor(couleur_fond)
    turtle.up()
    cercle(100, 120, 50, "white")
    cercle(60, 100, 70, couleur_fond)


def paysage():
    """dessine un paysage urbain avec des immeubles de largeur et hauteur aléatoires"""
    turtle.color("black")
    largeur_ecran = turtle.getscreen().window_width()
    x = -320
    while True:
        largeur = randint(50, 120)
        if x + largeur > largeur_ecran // 2:
            break
        hauteur = randint(120, 240)
        couleur = (randint(120, 190), randint(20, 90), randint(20, 90))
        building(x, -170, largeur, hauteur, couleur)
        x += largeur


def main():
    turtle.colormode(255)
    fond()
    paysage()
    turtle.exitonclick()


if __name__ == "__main__":
    main()
