"""
Test des opérations mathématiques avec des valeurs limites (cas particuliers)
Tests correspondant aux cas avec zéro de la matrice de test
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import mathematique

class TestOperationsLimites:
    """Test des opérations avec des valeurs limites et cas particuliers"""
    
    def test_addition_avec_zero(self):
        """Tests d'addition avec zéro"""
        # Test T3: addition(0, 0) = 0
        assert mathematique.addition(0, 0) == 0
        
        # Tests supplémentaires avec zéro
        assert mathematique.addition(5, 0) == 5
        assert mathematique.addition(0, 7) == 7
        assert mathematique.addition(-3, 0) == -3
        
    def test_soustraction_avec_zero(self):
        """Tests de soustraction avec zéro"""
        # Test T5: soustraction(0, 5) = -5
        assert mathematique.soustraction(0, 5) == -5
        
        # Test T6: soustraction(-3, -2) = -1
        assert mathematique.soustraction(-3, -2) == -1
        
        # Tests supplémentaires avec zéro
        assert mathematique.soustraction(0, 0) == 0
        assert mathematique.soustraction(8, 0) == 8
        assert mathematique.soustraction(0, -4) == 4
        
    def test_multiplication_avec_zero(self):
        """Tests de multiplication avec zéro"""
        # Test T9: multiplication(0, 100) = 0
        assert mathematique.multiplication(0, 100) == 0
        
        # Tests supplémentaires avec zéro
        assert mathematique.multiplication(0, 0) == 0
        assert mathematique.multiplication(50, 0) == 0
        assert mathematique.multiplication(0, -25) == 0
        assert mathematique.multiplication(-15, 0) == 0
        
    def test_division_cas_limites(self):
        """Tests de division avec cas limites"""
        # Test T12: division(1, 1) = 1
        assert mathematique.division(1, 1) == 1.0
        
        # Tests supplémentaires
        assert mathematique.division(0, 1) == 0.0
        assert mathematique.division(0, 5) == 0.0
        assert mathematique.division(0, -3) == 0.0
        
    def test_puissance_cas_limites(self):
        """Tests de puissance avec cas limites"""
        # Test T15: puissance(5, 0) = 1
        assert mathematique.puissance(5, 0) == 1
        
        # Test T16: puissance(10, 1) = 10
        assert mathematique.puissance(10, 1) == 10
        
        # Test T17: puissance(0, 1000) = 0
        assert mathematique.puissance(0, 1000) == 0
        
        # Tests supplémentaires
        assert mathematique.puissance(1, 100) == 1
        assert mathematique.puissance(-1, 2) == 1
        assert mathematique.puissance(-1, 3) == -1
        assert mathematique.puissance(2, 0) == 1
        assert mathematique.puissance(0, 5) == 0
        
    def test_operations_nombres_tres_grands(self):
        """Tests avec des nombres très grands"""
        assert mathematique.addition(1000000, 2000000) == 3000000
        assert mathematique.multiplication(1000, 1000) == 1000000
        
    def test_operations_nombres_tres_petits(self):
        """Tests avec des nombres très petits"""
        assert mathematique.addition(0.001, 0.002) == 0.003
        # Utiliser une approximation pour gérer les erreurs de précision flottante
        assert abs(mathematique.multiplication(0.1, 0.1) - 0.01) < 1e-10