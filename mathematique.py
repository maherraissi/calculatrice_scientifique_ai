import math

# ===== OPÉRATIONS DE BASE =====

def addition(a,b):
    return a + b

def soustraction(a,b):
    return a - b

def multiplication(a,b):
    return a * b

def division(a,b):
    if b != 0:
        return a / b
    else:
        return "Erreur : Division par zéro!"

def puissance(a,b):
    return a ** b

# ===== FONCTIONS SCIENTIFIQUES =====

# Fonctions trigonométriques (en radians)
def sinus(angle):
    """Calcule le sinus d'un angle en radians"""
    return math.sin(angle)

def cosinus(angle):
    """Calcule le cosinus d'un angle en radians"""
    return math.cos(angle)

def tangente(angle):
    """Calcule la tangente d'un angle en radians"""
    try:
        return math.tan(angle)
    except:
        return "Erreur : Tangente indéfinie"

# Fonctions trigonométriques inverses
def arcsinus(valeur):
    """Calcule l'arcsinus (en radians)"""
    if -1 <= valeur <= 1:
        return math.asin(valeur)
    else:
        return "Erreur : Valeur hors domaine [-1, 1]"

def arccosinus(valeur):
    """Calcule l'arccosinus (en radians)"""
    if -1 <= valeur <= 1:
        return math.acos(valeur)
    else:
        return "Erreur : Valeur hors domaine [-1, 1]"

def arctangente(valeur):
    """Calcule l'arctangente (en radians)"""
    return math.atan(valeur)

# Fonctions trigonométriques en degrés
def sinus_degres(angle):
    """Calcule le sinus d'un angle en degrés"""
    return math.sin(math.radians(angle))

def cosinus_degres(angle):
    """Calcule le cosinus d'un angle en degrés"""
    return math.cos(math.radians(angle))

def tangente_degres(angle):
    """Calcule la tangente d'un angle en degrés"""
    try:
        return math.tan(math.radians(angle))
    except:
        return "Erreur : Tangente indéfinie"

# Fonctions exponentielles et logarithmiques
def logarithme_naturel(valeur):
    """Calcule le logarithme naturel (ln)"""
    if valeur > 0:
        return math.log(valeur)
    else:
        return "Erreur : Logarithme non défini pour les nombres négatifs ou zéro"

def logarithme_base10(valeur):
    """Calcule le logarithme en base 10"""
    if valeur > 0:
        return math.log10(valeur)
    else:
        return "Erreur : Logarithme non défini pour les nombres négatifs ou zéro"

def logarithme_base(valeur, base):
    """Calcule le logarithme dans une base donnée"""
    if valeur > 0 and base > 0 and base != 1:
        return math.log(valeur, base)
    else:
        return "Erreur : Valeur ou base invalide"

def exponentielle(valeur):
    """Calcule e^valeur"""
    try:
        return math.exp(valeur)
    except OverflowError:
        return "Erreur : Résultat trop grand"

# Fonctions de racines
def racine_carree(valeur):
    """Calcule la racine carrée"""
    if valeur >= 0:
        return math.sqrt(valeur)
    else:
        return "Erreur : Racine carrée d'un nombre négatif"

def racine_cubique(valeur):
    """Calcule la racine cubique"""
    if valeur >= 0:
        return valeur ** (1/3)
    else:
        return -((-valeur) ** (1/3))

def racine_n(valeur, n):
    """Calcule la racine n-ième"""
    if n == 0:
        return "Erreur : Racine d'ordre zéro impossible"
    if valeur < 0 and n % 2 == 0:
        return "Erreur : Racine paire d'un nombre négatif"
    if valeur >= 0:
        return valeur ** (1/n)
    else:
        return -((-valeur) ** (1/n))

# Fonctions hyperboliques
def sinus_hyperbolique(valeur):
    """Calcule le sinus hyperbolique"""
    return math.sinh(valeur)

def cosinus_hyperbolique(valeur):
    """Calcule le cosinus hyperbolique"""
    return math.cosh(valeur)

def tangente_hyperbolique(valeur):
    """Calcule la tangente hyperbolique"""
    return math.tanh(valeur)

# Fonctions diverses
def valeur_absolue(valeur):
    """Calcule la valeur absolue"""
    return abs(valeur)

def factorielle(n):
    """Calcule la factorielle d'un entier positif"""
    if not isinstance(n, int) or n < 0:
        return "Erreur : Factorielle définie seulement pour les entiers positifs"
    return math.factorial(n)

def modulo(a, b):
    """Calcule le modulo (reste de la division)"""
    if b != 0:
        return a % b
    else:
        return "Erreur : Modulo par zéro"

def pgcd(a, b):
    """Calcule le plus grand commun diviseur"""
    return math.gcd(int(a), int(b))

def partie_entiere(valeur):
    """Retourne la partie entière"""
    return math.floor(valeur)

def arrondi(valeur, decimales=0):
    """Arrondit à un nombre de décimales donné"""
    return round(valeur, decimales)

# Constantes mathématiques
def pi():
    """Retourne la valeur de π"""
    return math.pi

def e():
    """Retourne la valeur de e (nombre d'Euler)"""
    return math.e

def conversion_radians_vers_degres(radians):
    """Convertit des radians en degrés"""
    return math.degrees(radians)

def conversion_degres_vers_radians(degres):
    """Convertit des degrés en radians"""
    return math.radians(degres)