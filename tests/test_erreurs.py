"""
Test des erreurs et cas exceptionnels
Tests correspondant aux erreurs comme la division par zéro
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import mathematique

class TestOperationsErreurs:
    """Test des opérations qui génèrent des erreurs"""
    
    def test_division_par_zero(self):
        """Test T13: division(10, 0) doit retourner un message d'erreur"""
        result = mathematique.division(10, 0)
        assert result == "Erreur : Division par zéro!"
        
    def test_division_par_zero_autres_cas(self):
        """Tests supplémentaires de division par zéro"""
        # Test avec différentes valeurs au numérateur
        assert mathematique.division(-5, 0) == "Erreur : Division par zéro!"
        assert mathematique.division(0, 0) == "Erreur : Division par zéro!"
        assert mathematique.division(1.5, 0) == "Erreur : Division par zéro!"
        assert mathematique.division(-100.7, 0) == "Erreur : Division par zéro!"
        
    def test_puissance_cas_speciaux(self):
        """Tests de puissance avec des cas potentiellement problématiques"""
        # Ces cas ne sont pas des erreurs mathématiques mais des cas limites
        
        # 0^0 est mathématiquement indéfini, mais Python retourne 1
        result = mathematique.puissance(0, 0)
        assert result == 1  # Comportement de Python
        
        # Puissance négative d'un entier (devrait fonctionner)
        result = mathematique.puissance(2, -2)
        assert result == 0.25
        
        # Puissance fractionnaire (devrait fonctionner)
        result = mathematique.puissance(4, 0.5)
        assert result == 2.0
        
    def test_operations_avec_nombres_extremes(self):
        """Tests avec des nombres extrêmement grands ou petits"""
        # Ces tests vérifient que les opérations gèrent correctement les limites numériques
        
        # Très grand nombre
        grand_nombre = 10**100
        assert mathematique.addition(grand_nombre, 1) == grand_nombre + 1
        
        # Très petit nombre
        petit_nombre = 10**-100
        assert mathematique.multiplication(petit_nombre, 2) == 2 * petit_nombre
        
    def test_types_de_donnees_valides(self):
        """Tests avec différents types de nombres valides"""
        # Entiers
        assert mathematique.addition(5, 3) == 8
        
        # Flottants
        assert mathematique.addition(5.5, 3.2) == 8.7
        
        # Mélange entier/flottant
        assert mathematique.addition(5, 3.5) == 8.5
        assert mathematique.addition(5.5, 3) == 8.5
        
        # Nombres négatifs
        assert mathematique.addition(-5, -3) == -8
        assert mathematique.soustraction(-5, -3) == -2