"""
Tests unitaires pour les fonctions scientifiques
Tests des fonctions trigonométriques, logarithmiques, racines et autres
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import math
import mathematique

class TestFonctionsScientifiques:
    """Test des nouvelles fonctions scientifiques"""
    
    # Tests des fonctions trigonométriques
    def test_fonctions_trigonometriques_radians(self):
        """Tests des fonctions trigonométriques en radians"""
        # Test avec valeurs connues
        assert abs(mathematique.sinus(0) - 0) < 1e-10
        assert abs(mathematique.sinus(math.pi/2) - 1) < 1e-10
        assert abs(mathematique.cosinus(0) - 1) < 1e-10
        assert abs(mathematique.cosinus(math.pi) - (-1)) < 1e-10
        assert abs(mathematique.tangente(0) - 0) < 1e-10
        assert abs(mathematique.tangente(math.pi/4) - 1) < 1e-10
        
    def test_fonctions_trigonometriques_degres(self):
        """Tests des fonctions trigonométriques en degrés"""
        assert abs(mathematique.sinus_degres(0) - 0) < 1e-10
        assert abs(mathematique.sinus_degres(90) - 1) < 1e-10
        assert abs(mathematique.cosinus_degres(0) - 1) < 1e-10
        assert abs(mathematique.cosinus_degres(180) - (-1)) < 1e-10
        assert abs(mathematique.tangente_degres(0) - 0) < 1e-10
        assert abs(mathematique.tangente_degres(45) - 1) < 1e-10
        
    def test_fonctions_trigonometriques_inverses(self):
        """Tests des fonctions trigonométriques inverses"""
        # Test arcsinus
        assert abs(mathematique.arcsinus(0) - 0) < 1e-10
        assert abs(mathematique.arcsinus(1) - math.pi/2) < 1e-10
        assert mathematique.arcsinus(2) == "Erreur : Valeur hors domaine [-1, 1]"
        
        # Test arccosinus
        assert abs(mathematique.arccosinus(1) - 0) < 1e-10
        assert abs(mathematique.arccosinus(0) - math.pi/2) < 1e-10
        assert mathematique.arccosinus(2) == "Erreur : Valeur hors domaine [-1, 1]"
        
        # Test arctangente
        assert abs(mathematique.arctangente(0) - 0) < 1e-10
        assert abs(mathematique.arctangente(1) - math.pi/4) < 1e-10
        
    # Tests des fonctions logarithmiques et exponentielles
    def test_logarithmes(self):
        """Tests des fonctions logarithmiques"""
        # Logarithme naturel
        assert abs(mathematique.logarithme_naturel(1) - 0) < 1e-10
        assert abs(mathematique.logarithme_naturel(math.e) - 1) < 1e-10
        assert mathematique.logarithme_naturel(0) == "Erreur : Logarithme non défini pour les nombres négatifs ou zéro"
        assert mathematique.logarithme_naturel(-1) == "Erreur : Logarithme non défini pour les nombres négatifs ou zéro"
        
        # Logarithme base 10
        assert abs(mathematique.logarithme_base10(1) - 0) < 1e-10
        assert abs(mathematique.logarithme_base10(10) - 1) < 1e-10
        assert abs(mathematique.logarithme_base10(100) - 2) < 1e-10
        assert mathematique.logarithme_base10(0) == "Erreur : Logarithme non défini pour les nombres négatifs ou zéro"
        
        # Logarithme dans une base quelconque
        assert abs(mathematique.logarithme_base(8, 2) - 3) < 1e-10
        assert abs(mathematique.logarithme_base(27, 3) - 3) < 1e-10
        assert mathematique.logarithme_base(0, 2) == "Erreur : Valeur ou base invalide"
        assert mathematique.logarithme_base(8, 1) == "Erreur : Valeur ou base invalide"
        
    def test_exponentielle(self):
        """Tests de la fonction exponentielle"""
        assert abs(mathematique.exponentielle(0) - 1) < 1e-10
        assert abs(mathematique.exponentielle(1) - math.e) < 1e-10
        assert abs(mathematique.exponentielle(2) - math.e**2) < 1e-10
        
    # Tests des fonctions de racines
    def test_racines(self):
        """Tests des fonctions de racines"""
        # Racine carrée
        assert mathematique.racine_carree(0) == 0
        assert mathematique.racine_carree(1) == 1
        assert mathematique.racine_carree(4) == 2
        assert mathematique.racine_carree(9) == 3
        assert mathematique.racine_carree(-1) == "Erreur : Racine carrée d'un nombre négatif"
        
        # Racine cubique
        assert abs(mathematique.racine_cubique(0) - 0) < 1e-10
        assert abs(mathematique.racine_cubique(1) - 1) < 1e-10
        assert abs(mathematique.racine_cubique(8) - 2) < 1e-10
        assert abs(mathematique.racine_cubique(27) - 3) < 1e-10
        assert abs(mathematique.racine_cubique(-8) - (-2)) < 1e-10
        
        # Racine n-ième
        assert mathematique.racine_n(0, 0) == "Erreur : Racine d'ordre zéro impossible"
        assert abs(mathematique.racine_n(16, 4) - 2) < 1e-10
        assert abs(mathematique.racine_n(32, 5) - 2) < 1e-10
        assert mathematique.racine_n(-4, 2) == "Erreur : Racine paire d'un nombre négatif"
        assert abs(mathematique.racine_n(-8, 3) - (-2)) < 1e-10
        
    # Tests des fonctions diverses
    def test_fonctions_diverses(self):
        """Tests des fonctions diverses"""
        # Valeur absolue
        assert mathematique.valeur_absolue(0) == 0
        assert mathematique.valeur_absolue(5) == 5
        assert mathematique.valeur_absolue(-5) == 5
        assert mathematique.valeur_absolue(-3.14) == 3.14
        
        # Factorielle
        assert mathematique.factorielle(0) == 1
        assert mathematique.factorielle(1) == 1
        assert mathematique.factorielle(5) == 120
        assert mathematique.factorielle(6) == 720
        assert mathematique.factorielle(-1) == "Erreur : Factorielle définie seulement pour les entiers positifs"
        
        # Modulo
        assert mathematique.modulo(10, 3) == 1
        assert mathematique.modulo(15, 4) == 3
        assert mathematique.modulo(8, 2) == 0
        assert mathematique.modulo(7, 0) == "Erreur : Modulo par zéro"
        
        # PGCD
        assert mathematique.pgcd(12, 8) == 4
        assert mathematique.pgcd(15, 25) == 5
        assert mathematique.pgcd(7, 3) == 1
        assert mathematique.pgcd(0, 5) == 5
        
        # Partie entière
        assert mathematique.partie_entiere(3.7) == 3
        assert mathematique.partie_entiere(-2.3) == -3
        assert mathematique.partie_entiere(5.0) == 5
        
        # Arrondi
        assert mathematique.arrondi(3.14159, 2) == 3.14
        assert mathematique.arrondi(3.14159, 4) == 3.1416
        assert mathematique.arrondi(2.5) == 2  # ou 3 selon la méthode d'arrondi
        
    # Tests des constantes
    def test_constantes(self):
        """Tests des constantes mathématiques"""
        assert abs(mathematique.pi() - math.pi) < 1e-10
        assert abs(mathematique.e() - math.e) < 1e-10
        
    # Tests des conversions
    def test_conversions(self):
        """Tests des conversions d'angles"""
        assert abs(mathematique.conversion_radians_vers_degres(0) - 0) < 1e-10
        assert abs(mathematique.conversion_radians_vers_degres(math.pi) - 180) < 1e-10
        assert abs(mathematique.conversion_radians_vers_degres(math.pi/2) - 90) < 1e-10
        
        assert abs(mathematique.conversion_degres_vers_radians(0) - 0) < 1e-10
        assert abs(mathematique.conversion_degres_vers_radians(180) - math.pi) < 1e-10
        assert abs(mathematique.conversion_degres_vers_radians(90) - math.pi/2) < 1e-10
        
    # Tests des fonctions hyperboliques
    def test_fonctions_hyperboliques(self):
        """Tests des fonctions hyperboliques"""
        assert abs(mathematique.sinus_hyperbolique(0) - 0) < 1e-10
        assert abs(mathematique.cosinus_hyperbolique(0) - 1) < 1e-10
        assert abs(mathematique.tangente_hyperbolique(0) - 0) < 1e-10
        
        # Test avec une valeur non nulle
        x = 1.0
        assert abs(mathematique.sinus_hyperbolique(x) - math.sinh(x)) < 1e-10
        assert abs(mathematique.cosinus_hyperbolique(x) - math.cosh(x)) < 1e-10
        assert abs(mathematique.tangente_hyperbolique(x) - math.tanh(x)) < 1e-10